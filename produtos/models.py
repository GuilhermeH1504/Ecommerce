from django.db import models

# Create your models here.
class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    ativo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'

    def __str__(self):
        return self.nome    
    
class Produto(models.Model):
    categoria    = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True)
    codigo       = models.CharField(max_length=15, unique=True)
    descricao    = models.CharField(max_length=80)
    ncm          = models.CharField(max_length=8)
    unidade      = models.CharField(max_length=6)
    preco_unit   = models.DecimalField(max_digits=10, decimal_places=2)
    aliq_icms    = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    qtd_estoque  = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    ativo        = models.BooleanField(default=True)
    id_abl       = models.IntegerField(null=True, blank=True)

    class Meta:
        verbose_name = 'Produto'

    def __str__(self):
        return f'{self.codigo} - {self.descricao}'


class Estoque(models.Model):
    produto          = models.ForeignKey(Produto, on_delete=models.PROTECT, related_name='estoques')
    deposito         = models.CharField(max_length=40)
    qtd_saldo        = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    qtd_reservada    = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    qtd_disponivel   = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    data_ult_mov     = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name = 'Estoque'

    def __str__(self):
        return f'{self.produto} - {self.deposito}'