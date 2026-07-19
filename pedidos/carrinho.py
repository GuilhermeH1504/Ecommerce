from produtos.models import Produto

class Carrinho:
    def __init__(self, request):
        self.session = request.session
        carrinho = self.session.get("carrinho")
        if carrinho is None:
            carrinho = self.session['carrinho'] = {}
        self.carrinho = carrinho

    def adicionar(self, produto, quantidade=1):
        produto_id = str(produto.id)
        if produto_id not in self.carrinho:
            self.carrinho[produto_id] = quantidade
        else:
            self.carrinho[produto_id] += quantidade
        self.salvar()

    def remover(self, produto):
        produto_id = str(produto.id)
        if produto_id in self.carrinho:
            del self.carrinho[produto_id]
            self.salvar()

    def obter_itens(self):
        produtos_ids = self.carrinho.keys()
        produtos = Produto.objects.filter(id__in=produtos_ids)
        
        itens = []
        for produto in produtos:
            quantidade = self.carrinho[str(produto.id)]
            subtotal = produto.preco_unit * quantidade
            itens.append({
                'produto': produto,
                'quantidade': quantidade,
                'subtotal': subtotal
            })
        return itens
    
    def total(self):
        return sum(item['subtotal'] for item in self.obter_itens())
    
    def limpar(self):
        self.session['carrinho'] = {}
        self.salvar()

    def salvar(self):
        self.session.modified = True