from django.shortcuts import render
from rest_framework import viewsets
from .models import Paciente
from .serializers import PacienteSerializers

class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializers