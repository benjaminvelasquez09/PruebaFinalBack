from django.db import models



class Paciente(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=100)
    edad = models.IntegerField()
    diagnostico = models.CharField(max_length=200)

def __str__(self):
    return self.nombre
