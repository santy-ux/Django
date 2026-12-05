"""
URL configuration for proveSANSS project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from proveSANSS.views import (
    home,
    logint,
    Registeruse,
    logoutuser,
    Proinsertar,
    Promostrar,
    Proeditar,
    Proeliminarss,
    Proeliminar,
    Produinsertar,
    Produmostrar, 
    Produeditar, 
    Produeliminar, 
    Produdetalle,
    inicio,
    Produfotos,
    Fotoeliminar,
    carro_detalle,
    Servmostrar,
    Servinsertar,
    Serveditar,
    Serveliminar,
    solicitar,
    Solimostrar,
    Solicambiar,
    Climostrar, 
    Cliformulario, 
    Clieliminar,Ventmostrar, 
    Ventformulario, 
    Venteliminar,
    Usumostrar, 
    Usuformulario, 
    Usueliminar

)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio),
    path('panel', home),
    path('User/login', logint),
    path('User/registro', Registeruse),
    path('User/salir', logoutuser),
    path('proveedor/insertar', Proinsertar),
    path('proveedor/mostrar', Promostrar),
    path('proveedor/editar/<str:idpro>', Proeditar),
    path('proveedor/eliminar/<str:idpro>', Proeliminarss),
    path('proveedor/eliminar', Proeliminar),
    path('producto/insertar', Produinsertar),
    path('producto/mostrar', Produmostrar),
    path('producto/editar/<str:idpro>', Produeditar),
    path('producto/eliminar', Produeliminar),
    path('producto/api', Produdetalle),
    path('clientes/inicio', inicio),
    path('producto/fotos/<str:idpro>', Produfotos),
    path('foto/eliminar', Fotoeliminar),
    path('carro/<str:idpro>', carro_detalle),
    path('servicio/mostrar', Servmostrar),
    path('servicio/insertar', Servinsertar),
    path('servicio/editar/<str:idserv>', Serveditar),
    path('servicio/eliminar', Serveliminar),
    path('solicitar', solicitar),
    path('solicitud/mostrar', Solimostrar),
    path('solicitud/cambiar', Solicambiar),
    path('cliente/mostrar', Climostrar),
    path('cliente/insertar', Cliformulario),
    path('cliente/editar/<int:idcli>', Cliformulario),
    path('cliente/eliminar', Clieliminar),
    path('venta/mostrar', Ventmostrar),
    path('venta/insertar', Ventformulario),
    path('venta/editar/<int:idven>', Ventformulario),
    path('venta/eliminar', Venteliminar),
    path('usuario/mostrar', Usumostrar),
    path('usuario/insertar', Usuformulario),
    path('usuario/editar/<int:idusu>', Usuformulario),
    path('usuario/eliminar', Usueliminar),
]
