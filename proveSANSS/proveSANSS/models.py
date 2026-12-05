from django.db import models

class Proveedor (models.Model):
    nombre=models.CharField(max_length=150)
    direccion=models.CharField(max_length=150)
    nit=models.CharField(max_length=20)
    email=models.CharField(max_length=50)
    observaciones=models.CharField(max_length=255)
    estado=models.CharField(max_length=10)

    class Meta:
        db_table='proveedor'
class Producto(models.Model):
    nombre = models.CharField(max_length=30)
    precio = models.FloatField()
    foto = models.CharField(max_length=100)
    cantidad = models.FloatField()
    descripcion = models.CharField(max_length=150)
    fecha = models.CharField(max_length=10)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)

    anio = models.IntegerField(default=2024)
    color = models.CharField(max_length=20, default='Blanco')
    tipo = models.CharField(max_length=20, default='Sedán')

    class Meta:
        db_table = 'producto'

class FotoProducto(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='fotos')
    foto = models.CharField(max_length=100)

    class Meta:
        db_table = 'foto_producto'

class Servicio(models.Model):
    nombre = models.CharField(max_length=60)
    descripcion = models.CharField(max_length=250)
    precio = models.FloatField(default=0)
    foto = models.CharField(max_length=100)

    class Meta:
        db_table = 'servicio'

class Solicitud(models.Model):
    tipo = models.CharField(max_length=10)
    interes = models.CharField(max_length=100)
    nombre = models.CharField(max_length=80)
    telefono = models.CharField(max_length=20)
    email = models.CharField(max_length=80, blank=True)
    mensaje = models.CharField(max_length=300, blank=True)
    estado = models.CharField(max_length=15, default='Nueva')
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'solicitud'

class Cliente(models.Model):
    nombre = models.CharField(max_length=80)
    documento = models.CharField(max_length=15, unique=True)
    telefono = models.CharField(max_length=15)
    email = models.CharField(max_length=80, blank=True)
    direccion = models.CharField(max_length=100, blank=True)

    class Meta:
        db_table = 'cliente'

class Venta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, null=True, blank=True)
    servicio = models.ForeignKey(Servicio, on_delete=models.PROTECT, null=True, blank=True)
    cantidad = models.IntegerField(default=0)
    valor_servicio = models.FloatField(default=0)
    total = models.FloatField(default=0)
    vendedor = models.CharField(max_length=60)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'venta'