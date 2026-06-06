from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Pessoal
from .serializers import PessoalSerializer

def home(request):
    pessoal = Pessoal.objects.first()
    certificados = []
    if pessoal and pessoal.usuario:
        certificados = pessoal.usuario.certificados.all()
        
    return render(request, 'portfolio/home.html', {
        'pessoal': pessoal,
        'certificados': certificados
    })

class PerfilDetail(generics.RetrieveUpdateAPIView):
    serializer_class = PessoalSerializer
    permission_classes = [IsAuthenticated]  
    
    def get_object(self):
        pessoal = Pessoal.objects.first()
        if pessoal:
            return pessoal
            
        perfil, created = Pessoal.objects.get_or_create(
            usuario=self.request.user,
            defaults={'nome': self.request.user.username},
        )
        return perfil