from django.db import models


class Colaborador(models.Model):
cpf = models.CharField('CPF', max_length=14, unique=True)
nome = models.CharField('Nome', max_length=200)
cargo = models.CharField('Cargo', max_length=100, blank=True)
setor = models.CharField('Setor', max_length=100, blank=True)
email = models.EmailField('E-mail', blank=True)
telefone = models.CharField('Telefone', max_length=20, blank=True)
ativo = models.BooleanField('Ativo', default=True)


class Meta:
ordering = ['nome']
verbose_name = 'Colaborador'
verbose_name_plural = 'Colaboradores'


def __str__(self):
return f"{self.nome} ({self.cpf})"