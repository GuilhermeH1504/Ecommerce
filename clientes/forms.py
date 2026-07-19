from django import forms
from .models import Clientes, Endereco

class ClientesForm(forms.ModelForm):
    class Meta:
        model = Clientes
        fields = ['name', 'cpf_cnpj', 'email', "phone", 'tipo_pessoa', 'limite_credito', "ativo"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Nome completo"}),
            "cpf_cnpj": forms.TextInput(attrs={"placeholder": "CPF ou CNPJ"}),
            "phone": forms.TextInput(attrs={"placeholder": "Telefone"}),
            "limite_credito": forms.NumberInput(attrs={"step": "0.01"}),
        }
    def clean_cpf_cnpj(self):
        cpf_cnpj = self.cleaned_data.get("cpf_cnpj")
        numeros = ''.join(filter(str.isdigit, cpf_cnpj))
        if len(numeros) not in (11, 14):
            raise forms.ValidationError("CPF deve ter 11 digitos ou CNPJ deve ter 14 digitos.")
        return cpf_cnpj
    
    def clean_phone(self):
        telefone = self.cleaned_data.get("phone")
        numeros = ''.join(filter(str.isdigit, telefone))
        if len(numeros) < 10:
            raise forms.ValidationError("Telefone deve ter pelo menos 10 digitos.")
        return telefone
    
class EnderecoForm(forms.ModelForm):
    class Meta:
        model = Endereco
        fields = ['logradouro', 'numero', 'complemento', 'bairro', 'cidade', 'estado', 'cep']
        widgets = {
            "logradouro": forms.TextInput(attrs={"placeholder": "Logradouro"}),
            "numero": forms.TextInput(attrs={"placeholder": "Número"}),
            "complemento": forms.TextInput(attrs={"placeholder": "Complemento"}),
            "bairro": forms.TextInput(attrs={"placeholder": "Bairro"}),
            "cidade": forms.TextInput(attrs={"placeholder": "Cidade"}),
            "estado": forms.TextInput(attrs={"placeholder": "Estado"}),
            "cep": forms.TextInput(attrs={"placeholder": "CEP"}),
        }
