from django.shortcuts import redirect, render, get_object_or_404
from .models import Clientes
from .forms import ClientesForm, EnderecoForm
from fiscal.models import NotaFiscal
from pedidos.models import Pedidos
from produtos.models import Produto

# Create your views here.
def home(request):
    context = {
        "total_clientes": Clientes.objects.count(),
        "total_produtos": Produto.objects.count(),
        "total_pedidos": Pedidos.objects.count(),
        "total_notas": NotaFiscal.objects.count(),
    }
    return render(request, "home.html", context)


def create_client(request):
    if request.method == "POST":
        form = ClientesForm(request.POST)
        endereco_form = EnderecoForm(request.POST)
        if form.is_valid() and endereco_form.is_valid():
            cliente = form.save()
            endereco = endereco_form.save(commit=False)
            endereco.cliente = cliente
            endereco.save()
            return redirect("list_clients")
    else:
        form = ClientesForm()
        endereco_form = EnderecoForm()

    return render(request, "create_client.html", {"form": form, "endereco_form": endereco_form})

def list_clients(request):
    clients = Clientes.objects.all()
    return render(request, "list_clients.html", {"clients": clients})

def edit_cliente(request, pk):
    cliente = get_object_or_404(Clientes, pk=pk)
    if request.method == "POST":
        form = ClientesForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect("list_clients")
    else:
        form = ClientesForm(instance=cliente)

    return render(request, "edit_cliente.html", {"form": form, "cliente": cliente})
    
def delete_cliente(request, pk):
    client = get_object_or_404(Clientes, pk=pk)
    if request.method == "POST":
        client.delete()
        return redirect("list_clients")
    return render(request, "delete_cliente.html", {"client": client})


