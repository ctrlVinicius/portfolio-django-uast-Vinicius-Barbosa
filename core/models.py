from django.db import models

class Pessoal(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    curso = models.CharField(max_length=100)
    periodo = models.CharField(max_length=50)
    email = models.EmailField()
    git = models.URLField()
    linked = models.URLField()
    url_imagem = models.URLField()

    def str(self):
        return self.nome


