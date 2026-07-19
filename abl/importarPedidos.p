using progress.json.objectmodel.jsonarray.
using progress.json.objectmodel.jsonobject.
using progress.json.objectmodel.objectmodelparser.

def var oParser     as objectmodelparser no-undo.
def var oPedidos    as jsonarray  no-undo.
def var oPedido     as jsonobject no-undo.
def var oItens      as jsonarray  no-undo.
def var oItem       as jsonobject no-undo.
def var oCliente    as jsonobject no-undo.

def var vPed        as int no-undo.
def var vIt         as int no-undo.
def var vNovoPed    as int no-undo.
def var vNovoItem   as int no-undo.
def var vImportados as int no-undo.

oParser  = new objectmodelparser().
oPedidos = cast(oParser:parsefile("C:\integracao\pedidos.json"), jsonarray).

do vPed = 1 to oPedidos:length:

    oPedido  = oPedidos:GetJsonObject(vPed).
    oCliente = oPedido:GetJsonObject("cliente").

    find first Pedido no-lock
        where Pedido.idPedidoDjango = oPedido:GetInteger("idPedidoDjango")
        no-error.

    if avail Pedido then next.

    vNovoPed = 0.
    for each Pedido no-lock by Pedido.idPedido descending:
        vNovoPed = Pedido.idPedido.
        leave.
    end.
    vNovoPed = vNovoPed + 1.

    create Pedido.
    assign
        Pedido.idPedido       = vNovoPed
        Pedido.idPedidoDjango = oPedido:GetInteger("idPedidoDjango")
        Pedido.idCliente      = oCliente:GetInteger("idCliente")
        Pedido.dataPedido     = date(oPedido:GetCharacter("dataPedido"))
        Pedido.valorTotal     = oPedido:GetDecimal("valorTotal")
        Pedido.valorFrete     = oPedido:GetDecimal("valorFrete")
        Pedido.observacao     = oPedido:GetCharacter("observacao")
        Pedido.situacao       = "P".

    oItens = oPedido:GetJsonArray("itens").

    do vIt = 1 to oItens:length:

        oItem = oItens:GetJsonObject(vIt).

        vNovoItem = 0.
        for each PedidoItem no-lock by PedidoItem.idPedidoItem descending:
            vNovoItem = PedidoItem.idPedidoItem.
            leave.
        end.
        vNovoItem = vNovoItem + 1.

        create PedidoItem.
        assign
            PedidoItem.idPedidoItem  = vNovoItem
            PedidoItem.idPedido      = vNovoPed
            PedidoItem.idProduto     = oItem:GetInteger("idProduto")
            PedidoItem.sequencia     = oItem:GetInteger("sequencia")
            PedidoItem.quantidade    = oItem:GetDecimal("quantidade")
            PedidoItem.valorUnitario = oItem:GetDecimal("valorUnitario")
            PedidoItem.valorDesconto = oItem:GetDecimal("valorDesconto")
            PedidoItem.valorTotal    = oItem:GetDecimal("valorTotal").
    end.

    vImportados = vImportados + 1.
end.

message vImportados "pedido(s) importado(s) com sucesso"
    view-as alert-box info.