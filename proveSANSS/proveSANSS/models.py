from django.db import models

class Proveedor (models.Model):
    nombre=models.CharField(max_length=150)
    direccion=models.CharField(max_length=150)
    nit=models.CharField(max_length=20)
    email=models.CharField(max_length=50)
    observaciones=models.CharField(max_length=255)
    estados=models.CharField(max_length=10)

class Meta:
    db_table='producto'