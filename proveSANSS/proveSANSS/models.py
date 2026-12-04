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