from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
import json
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.db import connection
from django.contrib import messages
from proveSANSS.models import Producto, Proveedor,FotoProducto, Servicio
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