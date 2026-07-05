from django import forms
from .models import NotaFiscal, Produto, NotaItem

class NotaFiscalForm(forms.ModelForm):
    class Meta:
        model = NotaFiscal
        fields = ['pedido', 'cliente', 'numero', 'serie', 'data_emissao', 'data_saida', 'valor_total', 'status', 'natureza_op']
        widgets = {
            'data_emissao': forms.DateInput(attrs={'type': 'date'}),
            'data_saida': forms.DateInput(attrs={'type': 'date'}),
            'valor_total': forms.NumberInput(attrs={'step': "0.01"}),
        }

class NotaItemForm(forms.ModelForm):
    class Meta:
        model = NotaItem
        fields = ['produto', 'sequencia', 'quantidade', 'valor_unit', 'valor_desc', 'ncm', 'aliq_icms']
        widgets = {
            'quantidade': forms.NumberInput(attrs={'step': "0.001"}),
            'valor_unit': forms.NumberInput(attrs={'step': "0.01"}),
            'valor_desc': forms.NumberInput(attrs={'step': "0.01"}),
            'aliq_icms': forms.NumberInput(attrs={'step': "0.01"}),
        }
