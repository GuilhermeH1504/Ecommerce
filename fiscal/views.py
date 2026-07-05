from django.shortcuts import get_object_or_404, render

from .models import NotaFiscal


def list_notas(request):
    notas = NotaFiscal.objects.all()
    return render(request, "list_notas.html", {"notas": notas})


def nota_detail(request, pk):
    nota = get_object_or_404(NotaFiscal, pk=pk)
    return render(request, "detail_nota.html", {"nota": nota})


