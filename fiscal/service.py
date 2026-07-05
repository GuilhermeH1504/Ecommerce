from .models import NotaFiscal

def gerar_nota_fiscal(serie):
    ultima_nota = NotaFiscal.objects.filter(serie=serie).order_by('-numero').first()    

    if ultima_nota is None:
        proximo_numero = 1
    else:
        proximo_numero = int(ultima_nota.numero) + 1

    return f"{proximo_numero:06d}"
