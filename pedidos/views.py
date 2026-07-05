from django.shortcuts import get_object_or_404, redirect, render

from .forms import PedidoForm
from .models import Pedidos


def list_pedidos(request):
    pedidos = Pedidos.objects.all()
    return render(request, "list_pedidos.html", {"pedidos": pedidos})


def create_pedido(request):
    if request.method == "POST":
        form = PedidoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("list_pedidos")
    else:
        form = PedidoForm()

    return render(request, "create_pedido.html", {"form": form})


def edit_pedido(request, pk):
    pedido = get_object_or_404(Pedidos, pk=pk)
    if request.method == "POST":
        form = PedidoForm(request.POST, instance=pedido)
        if form.is_valid():
            form.save()
            return redirect("list_pedidos")
    else:
        form = PedidoForm(instance=pedido)

    return render(request, "edit_pedido.html", {"form": form})


def delete_pedido(request, pk):
    pedido = get_object_or_404(Pedidos, pk=pk)
    if request.method == "POST":
        pedido.delete()
        return redirect("list_pedidos")

    return render(request, "delete_pedido.html", {"pedido": pedido})
