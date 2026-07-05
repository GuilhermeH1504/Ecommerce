from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto
from .forms import ProdutoForm

def list_produtos(request):
    produtos = Produto.objects.all()
    return render(request, "list_produtos.html", {"produtos": produtos})

def create_produto(request):
    if request.method == "POST":
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_produtos')
    else:
        form = ProdutoForm()
    return render(request, "create_produto.html", {"form": form})

def edit_produto(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    if request.method == "POST":
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            return redirect('list_produtos')
    else:
        form = ProdutoForm(instance=produto)
    return render(request, "edit_produto.html", {"form": form})

def delete_produto(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    if request.method == "POST":
        produto.delete()
        return redirect('list_produtos')
    return render(request, "delete_produto.html", {"produto": produto})
