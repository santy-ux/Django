from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
import json
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.db import connection
from django.contrib import messages
from django.db.models import ProtectedError
from django.db import transaction
from proveSANSS.models import Producto, Proveedor,FotoProducto, Servicio, Solicitud, Cliente, Venta
from functools import wraps

def solo_admin(vista):
    @wraps(vista)
    def envoltura(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('/User/login')
        if not request.user.is_staff:
            return redirect('/')
        return vista(request, *args, **kwargs)
    return envoltura

# ---------- Usuarios ----------
@solo_admin
def home(request):
    contexto = {
        'total_carros': Producto.objects.count(),
        'total_proveedores': Proveedor.objects.count(),
        'ultimos': Producto.objects.order_by('-id')[:5],
    }
    return render(request, 'proveedor/home.html', contexto)


def logint(request):
    if request.method == "POST":
        if request.POST.get('usu') and request.POST.get('pass'):
            user = authenticate(
                username=request.POST.get('usu'),
                password=request.POST.get('pass')
            )
            if user is not None:
                login(request, user)
                if user.is_staff:
                    return redirect("/panel")
                return redirect("/")
            else:
                mensajeerror = "Usuario o contraseña incorrecta, intente de nuevo"
                return render(request, 'usuarios/login.html', {'mensajeerror': mensajeerror})
    return render(request, 'usuarios/login.html')


def Registeruse(request):
    if request.method == "POST":  # validar que viene por POST
        # validar que todos los campos vienen llenos
        if (request.POST.get('user') and request.POST.get('nombre')
                and request.POST.get('apellido') and request.POST.get('email')
                and request.POST.get('pass')):
            # 1) primero revisar si el usuario ya existe
            if User.objects.filter(username=request.POST.get('user')).exists():
                mensajeerror = "Ese usuario ya existe, elige otro"
                return render(request, 'usuarios/login.html', {'mensajeerror': mensajeerror})
            # 2) si no existe, crearlo
            Usuario = User.objects.create_user(
                request.POST.get('user'),
                request.POST.get('email'),
                request.POST.get('pass')
            )
            Usuario.first_name = request.POST.get('nombre')
            Usuario.last_name = request.POST.get('apellido')
            Usuario.save()
            return redirect('/User/login')
    # GET, o POST con campos vacíos: mostrar el formulario
    return render(request, 'usuarios/login.html')


def logoutuser(request):
    logout(request)
    return redirect('/User/login')


# ---------- Proveedores (con rutinas SQL) ----------
@solo_admin
def Proinsertar(request):
    if request.method == "POST":
        if (
            request.POST.get('nombre')
            and request.POST.get('direccion')
            and request.POST.get('nit')
            and request.POST.get('email')
            and request.POST.get('observaciones')
        ):
            nombre = request.POST.get('nombre')
            direccion = request.POST.get('direccion')
            nit = request.POST.get('nit')
            email = request.POST.get('email')
            observaciones = request.POST.get('observaciones')

            insertar = connection.cursor()
            insertar.execute(
                "call p_insertarproveedor(%s,%s,%s,%s,%s)",
                [nombre, direccion, nit, email, observaciones]
            )
            return redirect('/proveedor/mostrar')
        else:
            mensa = 'Señor usuario falta datos'
            return render(
                request,
                'proveedor/insertar.html',
                {
                    'nombre': request.POST.get('nombre'),
                    'direccion': request.POST.get('direccion'),
                    'nit': request.POST.get('nit'),
                    'email': request.POST.get('email'),
                    'observaciones': request.POST.get('observaciones'),
                    'mensa': mensa,
                }
            )
    else:
        return render(request, 'proveedor/insertar.html')

@solo_admin
def Promostrar(request):
    mostrar = connection.cursor()
    mostrar.execute("call p_mostrarproveedores()")
    return render(request, 'proveedor/mostrar.html', {'mostrar': mostrar})

@solo_admin
def Proeditar(request, idpro):
    if request.method == "POST" and (
        request.POST.get('nombre')
        and request.POST.get('direccion')
        and request.POST.get('nit')
        and request.POST.get('email')
        and request.POST.get('observaciones')
    ):
        editar = connection.cursor()
        editar.execute(
            "call p_editarproveedor(%s,%s,%s,%s,%s,%s)",
            [
                request.POST.get('nombre'),
                request.POST.get('direccion'),
                request.POST.get('nit'),
                request.POST.get('email'),
                request.POST.get('observaciones'),
                idpro,
            ]
        )
        return redirect('/proveedor/mostrar')
    # GET, o POST incompleto: mostrar el formulario con los datos actuales
    proveedor = connection.cursor()
    proveedor.execute("call p_consuproveedor(%s)", [idpro])
    proveedor = proveedor.fetchone()
    return render(request, 'proveedor/editars.html', {'prover': proveedor})

@solo_admin
def Proeliminarss(request, idpro):
    eliminar = connection.cursor()
    eliminar.execute("call p_eliminarproveedor(%s)", [idpro])
    return redirect('/proveedor/mostrar')

@solo_admin
def Proeliminar(request):
    idpro = request.POST.get('idprover')
    eliminar = connection.cursor()
    eliminar.execute("call p_eliminarproveedor(%s)", [idpro])
    return redirect('/proveedor/mostrar')


# ---------- Productos (con el ORM de Django) ----------
@solo_admin
def Produinsertar(request):
    if request.method == "POST":
        if (
            request.POST.get('nombre')
            and request.POST.get('precio')
            and request.POST.get('fecha')
            and request.FILES.get('foto')
            and request.POST.get('cantidad')
            and request.POST.get('prover')
            and request.POST.get('descri')
            and request.POST.get('anio')
            and request.POST.get('color')
            and request.POST.get('tipo')
        ):
            foto = request.FILES['foto']
            image = FileSystemStorage()      # guarda en MEDIA_ROOT
            nombre_foto = image.save(foto.name, foto)  # devuelve el nombre final

            producto = Producto()
            producto.nombre = request.POST.get('nombre')
            producto.precio = request.POST.get('precio')
            producto.foto = nombre_foto
            producto.cantidad = request.POST.get('cantidad')
            producto.descripcion = request.POST.get('descri')
            producto.fecha = request.POST.get('fecha')
            producto.anio = request.POST.get('anio')
            producto.color = request.POST.get('color')
            producto.tipo = request.POST.get('tipo')
            producto.proveedor = Proveedor.objects.get(id=request.POST.get('prover'))
            producto.save()
            return redirect('/producto/mostrar')
        else:
            mensa = 'Señor usuario falta datos'
            return render(
                request,
                'productos/insertarpro.html',
                {
                    'nombre': request.POST.get('nombre'),
                    'precio': request.POST.get('precio'),
                    'fecha': request.POST.get('fecha'),
                    'cantidad': request.POST.get('cantidad'),
                    'descripcion': request.POST.get('descri'),
                    'provers': Proveedor.objects.all(),
                    'mensa': mensa,
                },
            )
    else:
        prover = Proveedor.objects.all()
        return render(request, 'productos/insertarpro.html', {'provers': prover})

@solo_admin
def Produmostrar(request):
    mostrar = Producto.objects.all()
    return render(request, 'productos/mostrarpro.html', {'mostrar': mostrar})

@solo_admin
def Produeditar(request, idpro):
    if request.method == "POST" and (
        request.POST.get('nombre')
        and request.POST.get('precio')
        and request.POST.get('fecha')
        and request.POST.get('cantidad')
        and request.POST.get('prover')
        and request.POST.get('descri')
    ):
        producto = Producto.objects.get(id=idpro)   # el producto que ya existe
        producto.nombre = request.POST.get('nombre')
        producto.precio = request.POST.get('precio')

        foto = request.FILES.get('foto')
        if foto:
            # subieron una foto nueva: borrar la anterior y guardar la nueva
            image = FileSystemStorage()
            image.delete(request.POST.get('fotoan'))
            producto.foto = image.save(foto.name, foto)
        else:
            # no subieron foto: se queda la anterior
            producto.foto = request.POST.get('fotoan')

        producto.cantidad = request.POST.get('cantidad')
        producto.descripcion = request.POST.get('descri')
        producto.fecha = request.POST.get('fecha')
        producto.proveedor = Proveedor.objects.get(id=request.POST.get('prover'))
        producto.anio = request.POST.get('anio')
        producto.color = request.POST.get('color')
        producto.tipo = request.POST.get('tipo')
        producto.save()
        return redirect('/producto/mostrar')

    # GET, o POST incompleto: mostrar el formulario con los datos actuales
    prover = Proveedor.objects.all()
    produc = Producto.objects.filter(id=idpro)
    return render(request, 'productos/editarpro.html', {'producs': produc, 'prover': prover})

@solo_admin
def Produeliminar(request):
    if request.method == "POST":
        Producto.objects.filter(id=request.POST.get('idprover')).delete()
        foto = request.POST.get('foto')
        if foto:
            FileSystemStorage().delete(foto)
    return redirect('/producto/mostrar')

@solo_admin
def Produdetalle(request):
    if request.method == 'POST':
        datos = json.loads(request.body or '{}')
        idpro = datos.get('idpro')
        p = Producto.objects.filter(id=idpro).first()
        if p is None:
            return JsonResponse([], safe=False)
        data = [{
            'fields': {
                'nombre': p.nombre,
                'precio': p.precio,
                'foto': p.foto,
                'cantidad': p.cantidad,
                'descripcion': p.descripcion,
                'fecha': p.fecha,
                'nombreprover': p.proveedor.nombre,
            }
        }]
        return JsonResponse(data, safe=False)
    return JsonResponse([], safe=False)

def inicio(request):
    destacados = Producto.objects.prefetch_related('fotos').order_by('-id')[:6]
    servicios = Servicio.objects.all()
    return render(request, 'clientes/inicio.html', {'destacados': destacados,'servicios': servicios})

@solo_admin
def Produfotos(request, idpro):
    producto = get_object_or_404(Producto, id=idpro)
    if request.method == 'POST':
        fs = FileSystemStorage()
        for f in request.FILES.getlist('fotos'):
            if f.content_type.startswith('image/'):
                nombre = fs.save(f.name, f)
                FotoProducto.objects.create(producto=producto, foto=nombre)
        return redirect(f'/producto/fotos/{idpro}')
    return render(request, 'productos/fotospro.html',
                  {'producto': producto, 'fotos': producto.fotos.all()})


@solo_admin
def Fotoeliminar(request):
    if request.method == 'POST':
        f = FotoProducto.objects.filter(id=request.POST.get('idfoto')).first()
        if f:
            idpro = f.producto_id
            FileSystemStorage().delete(f.foto)
            f.delete()
            return redirect(f'/producto/fotos/{idpro}')
    return redirect('/producto/mostrar')


def carro_detalle(request, idpro):
    carro = get_object_or_404(Producto, id=idpro)
    return render(request, 'clientes/detalle.html',
                  {'carro': carro, 'fotos': carro.fotos.all()})

# ---------- Servicios ----------
def _numero(valor):
    try:
        return max(float(valor), 0)
    except (TypeError, ValueError):
        return 0


@solo_admin
def Servmostrar(request):
    servicios = Servicio.objects.order_by('-id')
    return render(request, 'servicios/mostrarserv.html', {'servicios': servicios})


@solo_admin
def Servinsertar(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        precio = _numero(request.POST.get('precio'))
        foto = request.FILES.get('foto')

        if not nombre or not descripcion or not foto:
            messages.error(request, 'Nombre, descripción e imagen son obligatorios')
        elif not foto.content_type.startswith('image/'):
            messages.error(request, 'El archivo debe ser una imagen')
        else:
            nombre_foto = FileSystemStorage().save(foto.name, foto)
            Servicio.objects.create(
                nombre=nombre,
                descripcion=descripcion,
                precio=precio,
                foto=nombre_foto,
            )
            messages.success(request, 'Servicio guardado correctamente')
            return redirect('/servicio/mostrar')
    return render(request, 'servicios/insertarserv.html')


@solo_admin
def Serveditar(request, idserv):
    servicio = get_object_or_404(Servicio, id=idserv)
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        precio = _numero(request.POST.get('precio'))
        foto = request.FILES.get('foto')

        if not nombre or not descripcion:
            messages.error(request, 'El nombre y la descripción son obligatorios')
        elif foto and not foto.content_type.startswith('image/'):
            messages.error(request, 'El archivo debe ser una imagen')
        else:
            if foto:
                fs = FileSystemStorage()
                if servicio.foto:
                    fs.delete(servicio.foto)
                servicio.foto = fs.save(foto.name, foto)
            servicio.nombre = nombre
            servicio.descripcion = descripcion
            servicio.precio = precio
            servicio.save()
            messages.success(request, 'Servicio actualizado correctamente')
            return redirect('/servicio/mostrar')
    return render(request, 'servicios/editarserv.html', {'servicio': servicio})


@solo_admin
def Serveliminar(request):
    if request.method == 'POST':
        servicio = Servicio.objects.filter(id=request.POST.get('idserv')).first()
        if servicio:
            if servicio.foto:
                FileSystemStorage().delete(servicio.foto)
            servicio.delete()
            messages.success(request, 'Servicio eliminado')
        else:
            messages.error(request, 'No se encontró el servicio')
    return redirect('/servicio/mostrar')

# Público: recibe el formulario de cotización / solicitud de servicio
def solicitar(request):
    if request.method == 'POST':
        tipo = request.POST.get('tipo', '')
        interes = request.POST.get('interes', '').strip()
        nombre = request.POST.get('nombre', '').strip()
        telefono = request.POST.get('telefono', '').strip()
        email = request.POST.get('email', '').strip()
        mensaje = request.POST.get('mensaje', '').strip()

        if tipo not in ('carro', 'servicio'):
            messages.error(request, 'Solicitud no válida.')
        elif len(nombre) < 3:
            messages.error(request, 'Escribe tu nombre completo.')
        elif not telefono.isdigit() or not (7 <= len(telefono) <= 15):
            messages.error(request, 'El teléfono debe tener solo números (entre 7 y 15 dígitos).')
        else:
            Solicitud.objects.create(tipo=tipo, interes=interes, nombre=nombre,
                                     telefono=telefono, email=email, mensaje=mensaje)
            messages.success(request, '¡Recibimos tu solicitud! Un asesor te contactará pronto.')
    return redirect('/#contacto')


# Admin: lista de solicitudes
@solo_admin
def Solimostrar(request):
    solicitudes = Solicitud.objects.order_by('-fecha')
    return render(request, 'solicitudes/mostrarsoli.html', {'solicitudes': solicitudes})


# Admin: cambiar estado (Nueva / Atendida / Cerrada) o eliminar
@solo_admin
def Solicambiar(request):
    if request.method == 'POST':
        s = get_object_or_404(Solicitud, id=request.POST.get('idsoli'))
        if request.POST.get('accion') == 'eliminar':
            s.delete()
            messages.success(request, 'Solicitud eliminada.')
        else:
            s.estado = request.POST.get('estado', 'Nueva')
            s.save()
            messages.success(request, 'Estado actualizado.')
    return redirect('/solicitud/mostrar')

@solo_admin
def Climostrar(request):
    clientes = Cliente.objects.order_by('nombre')
    return render(request, 'cliente/mostrarcli.html', {'clientes': clientes})


@solo_admin
def Cliformulario(request, idcli=None):
    obj = get_object_or_404(Cliente, id=idcli) if idcli else None
    d = {}
    if obj:
        d = {'nombre': obj.nombre, 'documento': obj.documento, 'telefono': obj.telefono,
             'email': obj.email, 'direccion': obj.direccion}

    if request.method == 'POST':
        campos = ('nombre', 'documento', 'telefono', 'email', 'direccion')
        d = {k: request.POST.get(k, '').strip() for k in campos}
        error = None
        if len(d['nombre']) < 3:
            error = 'El nombre debe tener al menos 3 caracteres.'
        elif not d['documento'].isdigit() or not (5 <= len(d['documento']) <= 15):
            error = 'El documento debe tener solo números (entre 5 y 15 dígitos).'
        elif not d['telefono'].isdigit() or not (7 <= len(d['telefono']) <= 15):
            error = 'El teléfono debe tener solo números (entre 7 y 15 dígitos).'
        elif d['email'] and '@' not in d['email']:
            error = 'El correo no es válido.'
        elif Cliente.objects.filter(documento=d['documento']).exclude(id=obj.id if obj else None).exists():
            error = 'Ya existe un cliente con ese documento.'

        if error:
            messages.error(request, error)
        else:
            if not obj:
                obj = Cliente()
            for k, v in d.items():
                setattr(obj, k, v)
            obj.save()
            messages.success(request, 'Cliente guardado correctamente.')
            return redirect('/cliente/mostrar')

    return render(request, 'cliente/formcli.html', {'d': d, 'obj': obj})


@solo_admin
def Clieliminar(request):
    if request.method == 'POST':
        c = get_object_or_404(Cliente, id=request.POST.get('idcli'))
        try:
            c.delete()
            messages.success(request, 'Cliente eliminado.')
        except ProtectedError:
            messages.error(request, 'No se puede eliminar: el cliente tiene ventas registradas.')
    return redirect('/cliente/mostrar')

@solo_admin
def Ventformulario(request, idven=None):
    obj = get_object_or_404(Venta, id=idven) if idven else None
    clientes = Cliente.objects.order_by('nombre')
    carros = Producto.objects.filter(cantidad__gt=0).order_by('nombre')
    servicios = Servicio.objects.order_by('nombre')
    d = {}
    if obj:
        d = {'cliente': str(obj.cliente_id)}

    if request.method == 'POST':
        idcli = request.POST.get('cliente', '')
        idpro = request.POST.get('producto', '')
        idserv = request.POST.get('servicio', '')
        cant = request.POST.get('cantidad', '1').strip()
        valor = request.POST.get('valor_servicio', '0').strip() or '0'
        d = {'cliente': idcli, 'producto': idpro, 'servicio': idserv,
             'cantidad': cant, 'valor_servicio': valor}

        cliente = Cliente.objects.filter(id=idcli).first() if idcli.isdigit() else None
        producto = Producto.objects.filter(id=idpro).first() if idpro.isdigit() else None
        servicio = Servicio.objects.filter(id=idserv).first() if idserv.isdigit() else None
        try:
            valor_num = float(valor)
        except ValueError:
            valor_num = -1

        if not cliente:
            messages.error(request, 'Selecciona un cliente.')
        elif obj:
            obj.cliente = cliente
            obj.save()
            messages.success(request, 'Venta actualizada correctamente.')
            return redirect('/venta/mostrar')
        elif not producto and not servicio:
            messages.error(request, 'Selecciona un carro, un servicio o ambos.')
        elif producto and (not cant.isdigit() or int(cant) < 1):
            messages.error(request, 'La cantidad debe ser un número mayor a 0.')
        elif producto and int(cant) > producto.cantidad:
            messages.error(request, 'Solo hay ' + str(int(producto.cantidad)) + ' unidad(es) disponibles.')
        elif servicio and valor_num < 0:
            messages.error(request, 'El valor del servicio no es válido.')
        else:
            n = int(cant) if producto else 0
            total = 0
            with transaction.atomic():
                if producto:
                    producto.cantidad = producto.cantidad - n
                    producto.save(update_fields=['cantidad'])
                    total = total + producto.precio * n
                if servicio:
                    total = total + valor_num
                Venta.objects.create(cliente=cliente, producto=producto, servicio=servicio,
                                     cantidad=n, valor_servicio=valor_num if servicio else 0,
                                     total=total, vendedor=request.user.username)
            messages.success(request, 'Venta registrada correctamente.')
            return redirect('/venta/mostrar')

    return render(request, 'venta/formven.html',
                  {'d': d, 'obj': obj, 'clientes': clientes, 'carros': carros, 'servicios': servicios})


@solo_admin
def Venteliminar(request):
    if request.method == 'POST':
        v = get_object_or_404(Venta, id=request.POST.get('idven'))
        with transaction.atomic():
            if v.producto:
                p = v.producto
                p.cantidad = p.cantidad + v.cantidad
                p.save(update_fields=['cantidad'])
            v.delete()
        messages.success(request, 'Venta eliminada y stock devuelto al inventario.')
    return redirect('/venta/mostrar')

@solo_admin
def Ventmostrar(request):
    ventas = Venta.objects.select_related('cliente', 'producto', 'servicio').order_by('-fecha')
    total = sum(v.total for v in ventas)
    return render(request, 'venta/mostrarven.html', {'ventas': ventas, 'total': total})

def solo_super(vista):
    @wraps(vista)
    def interna(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('/User/login')
        if not request.user.is_superuser:
            messages.error(request, 'Solo el administrador puede gestionar usuarios.')
            return redirect('/panel')
        return vista(request, *args, **kwargs)
    return interna


def _rol(u):
    if u.is_superuser:
        return 'admin'
    if u.is_staff:
        return 'vendedor'
    return 'cliente'


@solo_super
def Usumostrar(request):
    usuarios = list(User.objects.order_by('username'))
    for u in usuarios:
        u.rol = _rol(u)
    return render(request, 'usuario/mostrarusu.html', {'usuarios': usuarios})


@solo_super
def Usuformulario(request, idusu=None):
    obj = get_object_or_404(User, id=idusu) if idusu else None
    d = {}
    if obj:
        d = {'username': obj.username, 'first_name': obj.first_name, 'email': obj.email, 'rol': _rol(obj)}

    if request.method == 'POST':
        d = {k: request.POST.get(k, '').strip() for k in ('username', 'first_name', 'email', 'rol')}
        clave = request.POST.get('password', '')
        error = None
        if len(d['username']) < 4 or ' ' in d['username']:
            error = 'El usuario debe tener mínimo 4 caracteres y sin espacios.'
        elif d['rol'] not in ('admin', 'vendedor', 'cliente'):
            error = 'Selecciona un rol válido.'
        elif d['email'] and '@' not in d['email']:
            error = 'El correo no es válido.'
        elif User.objects.filter(username=d['username']).exclude(id=obj.id if obj else None).exists():
            error = 'Ese nombre de usuario ya existe.'
        elif not obj and len(clave) < 6:
            error = 'La contraseña debe tener mínimo 6 caracteres.'
        elif obj and clave and len(clave) < 6:
            error = 'La nueva contraseña debe tener mínimo 6 caracteres.'

        if error:
            messages.error(request, error)
        else:
            if obj:
                u = obj
            else:
                u = User(username=d['username'])
            u.username = d['username']
            u.first_name = d['first_name']
            u.email = d['email']
            rol = 'admin' if u.id == request.user.id else d['rol']
            u.is_superuser = (rol == 'admin')
            u.is_staff = rol in ('admin', 'vendedor')
            if clave:
                u.set_password(clave)
            u.save()
            messages.success(request, 'Usuario guardado correctamente.')
            return redirect('/usuario/mostrar')

    return render(request, 'usuario/formusu.html', {'d': d, 'obj': obj})


@solo_super
def Usueliminar(request):
    if request.method == 'POST':
        u = get_object_or_404(User, id=request.POST.get('idusu'))
        if u.id == request.user.id:
            messages.error(request, 'No puedes eliminar tu propio usuario.')
        else:
            u.delete()
            messages.success(request, 'Usuario eliminado.')
    return redirect('/usuario/mostrar')