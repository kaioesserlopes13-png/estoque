

# solicitacoes/repositorio.py — onde as solicitações de compra ficam guardadas

 

_pedidos = []

 

 

# Próximo número no formato do sistema: 2026-0001, 2026-0002...

def proximo_numero():

    return "2026-" + str(len(_pedidos) + 1).zfill(4)

 

 

# Devolve a SolicitacaoCompra com esse número, ou None

def buscar(numero):

    for p in _pedidos:

        if p.numero == numero:

            return p

    return None

 

 

# Devolve todas as solicitações

def listar():

    return _pedidos

 

 

# Guarda uma solicitação nova

def salvar(pedido):

    _pedidos.append(pedido)