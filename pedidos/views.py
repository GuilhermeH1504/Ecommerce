import json
import os

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PedidoForm
from .models import Pedidos

from .carrinho import Carrinho
from produtos.models import Produto


def list_pedidos(request):
    pedidos = Pedidos.objects.all().order_by('-criado_em')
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


def exporta_pedidos_json(request):
    pedidos = Pedidos.objects.filter(status='P').prefetch_related('itens')

    dados = []
    for pedido in pedidos:
        itens = []
        for item in pedido.itens.all():
            itens.append({
                'idProduto': item.produto.id_abl,
                'codigo': item.produto.codigo,
                'sequencia': item.sequencia,
                'quantidade': float(item.quantidade),
                'valorUnitario': float(item.valor_unit),
                'valorDesconto': float(item.valor_desc),
                'valorTotal': float(item.valor_total),
            })

        dados.append({
            'idPedidoDjango': pedido.id,
            'idPedidoAbl': pedido.id_abl,
            'dataPedido': pedido.data_pedido.strftime('%Y-%m-%d'),
            'valorTotal': float(pedido.valor_total),
            'valorFrete': float(pedido.valor_frete),
            'observacao': pedido.observacao,
            'cliente': {
                'nome': pedido.cliente.name,
                'cpfCnpj': pedido.cliente.cpf_cnpj,
            },
            'endereco': {
                'logradouro': pedido.endereco.logradouro,
                'cidade': pedido.endereco.cidade,
                'cep': pedido.endereco.cep,
            },
            'itens': itens,
        })

    caminho = r'C:\integracao\pedidos.json'
    os.makedirs(os.path.dirname(caminho), exist_ok=True)

    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)

    messages.success(request, f"{len(dados)} pedido(s) exportado(s) com sucesso!")
    return redirect("list_pedidos")

def adicionar_ao_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    carrinho = Carrinho(request)
    carrinho.adicionar(produto)
    messages.success(request, f"{produto.descricao} adicionado ao carrinho.")
    return redirect("ver_carrinho")

def ver_carrinho(request): 
    carrinho = Carrinho(request)
    itens = carrinho.obter_itens()
    total  = carrinho.total()
    return render(request, "carrinho.html", {"itens": itens, "total": total})

def remover_do_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    carrinho = Carrinho(request)
    carrinho.remover(produto)
    messages.success(request, f"{produto.descricao} removido do carrinho.")
    return redirect("ver_carrinho")

def finalizar_pedido(request):
    carrinho = Carrinho(request)
    itens = carrinho.obter_itens()
    total = carrinho.total()

    if not itens:
        messages.error(request, "Carrinho esta vazio.")
        return redirect("Ver_carrinho")
    
    if request.method == "POST":
        form = PedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.valor_total = total
            pedido.save()

            for sequencia, item in enumerate(itens, start=1):
                pedido.itens.create(
                    pedido=pedido,
                    produto=item['produto'],
                    sequencia=sequencia,
                    quantidade=item['quantidade'],
                    valor_unit=item['produto'].preco_unit,
                    valor_desc=0,
                    valor_total=item['subtotal']
                )
            carrinho.limpar()
            messages.success(request, f"Pedido {pedido.id} finalizado com sucesso")
            return redirect("list_pedidos")
    else:
        form = PedidoForm()
    return render(request, "finalizar_pedido.html", {"form": form, "itens": itens, "total": total})



