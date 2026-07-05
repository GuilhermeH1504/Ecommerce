from django.db import models
from clientes.models import Clientes
from pedidos.models import Pedidos


# Create your models here.

class NotaFiscal(models.Model):
    STATUS_CHOICES = [
        ('P', 'Pendente'),
        ('A', 'Aprovada'),
        ('R', 'Rejeitada'),
        ('C', 'Cancelada'),
    ] 

    pedido = models.ForeignKey(Pedidos, on_delete=models.PROTECT)
    cliente = models.ForeignKey(Clientes, on_delete=models.PROTECT)
    numero = models.CharField(max_length=20, unique=True)
    serie = models.CharField(max_length=10)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='P')
    quantidade = models.DecimalField(max_digits=10, decimal_places=3)
    valor_unit = models.DecimalField(max_digits=10, decimal_places=2)
    valor_desc = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    valor_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    ncm = models.CharField(max_length=8)
    aliq_icms = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    class Meta:
        verbose_name = 'Nota Fiscal'
        verbose_name_plural = 'Notas Fiscais'

    def __str__(self):
        return f'Nota Fiscal {self.numero}/{self.serie}'
