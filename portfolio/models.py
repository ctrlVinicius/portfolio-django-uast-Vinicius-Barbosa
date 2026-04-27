from django.db import models

class Certificado(models.Model):
    descricao = models.CharField(max_length=255)

    def str(self):
        return self.descricao

class Projeto(models.Model):
    TIPO_CHOICES = [
        ('Pessoal', 'Pessoal'),
        ('Disciplina', 'Disciplina'),
    ]
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    link_git = models.URLField()

    def str(self):
        return self.nome
