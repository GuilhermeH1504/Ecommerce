from django import forms

from .models import PedidoItem, Pedidos


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedidos
        fields = ['cliente', 'endereco', 'data_entrega', 'valor_frete', 'observacao']

        widgets = {
            
            'data_entrega': forms.DateInput(attrs={'type': 'date'}),
            'valor_frete': forms.NumberInput(attrs={'step': "0.01"}),
            'observacao': forms.Textarea(attrs={'rows': 4}),
        }
    def clean_valor_frete(self):
        valor_frete = self.cleaned_data.get('valor_frete')
        if valor_frete < 0:
            raise forms.ValidationError("O valor do frete nao pode ser negativo.")
        return valor_frete

class PedidoItemForm(forms.ModelForm):
    class Meta:
        model = PedidoItem
        fields = ['produto', 'quantidade', 'valor_unit', 'valor_desc']
        widgets = {
            'quantidade': forms.NumberInput(attrs={'step': "0.001"}),
            'valor_unit': forms.NumberInput(attrs={'step': "0.01"}),
            'valor_desc': forms.NumberInput(attrs={'step': "0.01"}),
        }
