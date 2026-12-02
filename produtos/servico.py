# produtos/servico.py — as regras de produtos e estoque

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


# Qualquer pessoa logada vê o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()


# Entrada de estoque: só o almoxarifado, quantidade positiva e produto existente
def entrada(quem, codigo, qtd):
    # 1) permissão: quem não movimenta estoque recebe 403
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    # 2) quantidade: zero ou negativa recebe 422
    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")
    # 3) a classe Almoxarifado devolve False se o produto não existe: 404
    if not repo.almoxarifado().entrada(codigo, qtd):
        raise nao_encontrado("Produto não encontrado.")
    # deu certo: devolve os dados atualizados do produto
    return repo.buscar(codigo).listar_produtos()


# Saída de estoque: só o almoxarifado, produto existente e saldo suficiente
def saida(quem, codigo, qtd):
    # 1) permissão: mesma regra da entrada
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    # 2) busca o produto; se não achar, 404
    produto = repo.buscar(codigo)
    if produto is None:
        raise nao_encontrado("Produto não encontrado.")
    # 3) a classe Produto devolve False se não há saldo: 422
    if not produto.saida(qtd):
        raise recusado("Saldo insuficiente: há " + str(produto.quantidade) + " em estoque.")
    # deu certo: devolve os dados atualizados do produto
    return produto.listar_produtos()
