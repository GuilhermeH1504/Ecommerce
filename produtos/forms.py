from django import forms
from .models import Produto

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['categoria', 'codigo', 'descricao', 'ncm', 'unidade', 'preco_unit', 'aliq_icms', 'qtd_estoque', 'ativo']


    def clean_preco_unit(self):
        preco_unit = self.cleaned_data.get('preco_unit')
        if preco_unit <= 0:
            raise forms.ValidationError('O preço deve ser maior que zero.')
        return preco_unit
    
    def clean_qtd_estoque(self):
        qtd_estoque = self.cleaned_data.get('qtd_estoque')
        if qtd_estoque < 0:
            raise forms.ValidationError('O estoque não pode ser negativo.')
        return qtd_estoque
