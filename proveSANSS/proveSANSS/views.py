from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.db import connection

from proveSANSS.models import Proveedor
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
                return render(request, 'Usuarios/login.html', {'mensajeerror': mensajeerror})
    return render(request, 'Usuarios/login.html')


def Registeruse(request):
    if request.method == "POST":  # validar que viene por POST
        # validar que todos los campos vienen llenos
        if (request.POST.get('user') and request.POST.get('nombre')
                and request.POST.get('apellido') and request.POST.get('email')
                and request.POST.get('pass')):
            Usuario = User.objects.create_user(
                request.POST.get('user'),
                request.POST.get('email'),
                request.POST.get('pass')
            )
            Usuario.first_name = request.POST.get('nombre')
            Usuario.last_name = request.POST.get('apellido')
            Usuario.save()
            return redirect('/User/login')


def logoutuser(request):
    logout(request)
    return redirect('/User/login')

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
            return redirect('/Proveedor/mostrar')
        else:
            nombre = request.POST.get('nombre')
            direccion = request.POST.get('direccion')
            nit = request.POST.get('nit')
            email = request.POST.get('email')
            observaciones = request.POST.get('observaciones')
            mensa = 'Señor usuario falta datos'
            return render(
                request,
                'proveedor/insertar.html',
                {
                    'nombre': nombre,
                    'direccion': direccion,
                    'nit': nit,
                    'email': email,
                    'observaciones': observaciones,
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
                "call p_editarproveedor(%s,%s,%s,%s,%s,%s)",
                [nombre, direccion, nit, email, observaciones, idpro]
            )
            return redirect('/Proveedor/mostrar')
    else:
        proveedor = connection.cursor()
        proveedor.execute("call p_consuproveedor('" + idpro + "')")
        proveedor = proveedor.fetchone()
        return render(request, 'proveedor/editars.html', {'prover': proveedor})

def Proeliminar(request, idpro):
    eliminar = connection.cursor()
    eliminar.execute("call p_eliminarproveedor(%s)", [idpro])
    return redirect('/Proveedor/mostrar')

def Proeliminar(request):
    idpro = request.POST.get('idprover')
    eliminar = connection.cursor()
    eliminar.execute("call p_eliminarproveedor(%s)", [idpro])
    return redirect('/Proveedor/mostrar')