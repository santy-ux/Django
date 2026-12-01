from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
import json
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.db import connection

from proveSANSS.models import Producto, Proveedor


# ---------- Usuarios ----------

def home(request):
    if request.user.is_authenticated:
        return render(request, 'proveedor/home.html')
    else:
        return redirect('/User/login')


def logint(request):
    if request.method == "POST":
        if request.POST.get('usu') and request.POST.get('pass'):
            user = authenticate(
                username=request.POST.get('usu'),
                password=request.POST.get('pass')
            )
            if user is not None:
                login(request, user)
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


def Promostrar(request):
    mostrar = connection.cursor()
    mostrar.execute("call p_mostrarproveedores()")
    return render(request, 'proveedor/mostrar.html', {'mostrar': mostrar})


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


def Proeliminarss(request, idpro):
    eliminar = connection.cursor()
    eliminar.execute("call p_eliminarproveedor(%s)", [idpro])
    return redirect('/proveedor/mostrar')


def Proeliminar(request):
    idpro = request.POST.get('idprover')
    eliminar = connection.cursor()
    eliminar.execute("call p_eliminarproveedor(%s)", [idpro])
    return redirect('/proveedor/mostrar')


# ---------- Productos (con el ORM de Django) ----------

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


def Produmostrar(request):
    mostrar = Producto.objects.all()
    return render(request, 'productos/mostrarpro.html', {'mostrar': mostrar})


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
        producto.save()
        return redirect('/producto/mostrar')

    # GET, o POST incompleto: mostrar el formulario con los datos actuales
    prover = Proveedor.objects.all()
    produc = Producto.objects.filter(id=idpro)
    return render(request, 'productos/editarpro.html', {'producs': produc, 'prover': prover})


def Produeliminar(request):
    if request.method == "POST":
        Producto.objects.filter(id=request.POST.get('idprover')).delete()
        foto = request.POST.get('foto')
        if foto:
            FileSystemStorage().delete(foto)
    return redirect('/producto/mostrar')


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
