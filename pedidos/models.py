from django.db import models

from clientes.models import Endereco, Clientes
from produtos.models import Produto

# Create your models here.

class Pedidos(models.Model):
    STATUS_CHOICES = [
        ('P', 'Pendente'),
        ('A', 'Aprovado'),
        ('R', 'Rejeitado'),
        ('C', 'Cancelado'),
    ]
    cliente      = models.ForeignKey(Clientes, on_delete=models.PROTECT)
    endereco     = models.ForeignKey(Endereco, on_delete=models.PROTECT)
    data_pedido  = models.DateField(auto_now_add=True)
    data_entrega = models.DateField(null=True, blank=True)
    status       = models.CharField(max_length=1, choices=STATUS_CHOICES, default='P')
    valor_total  = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    valor_frete  = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    observacao   = models.TextField(max_length=200, blank=True)
    id_abl       = models.IntegerField(null=True, blank=True)
    criado_em    = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'

    def __str__(self):
        return f'Pedido {self.id} - {self.cliente.name} - {self.data_pedido}'
    
class PedidoItem(models.Model):
    pedido = models.ForeignKey(Pedidos, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    sequencia = models.IntegerField()
    quantidade = models.DecimalField(max_digits=10, decimal_places=3)
    valor_unit = models.DecimalField(max_digits=10, decimal_places=2)
    valor_desc = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    valor_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        verbose_name = 'Item do Pedido'
        verbose_name_plural = 'Itens do Pedido'

    def __str__(self):
        return f'{self.sequencia} - {self.produto}'
    
    
