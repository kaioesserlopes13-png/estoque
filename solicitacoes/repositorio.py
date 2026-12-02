
# solicitacoes/repositorio.py
# Responsável por salvar e buscar solicitações no MySQL.

from datetime import date

from banco.conexao import conectar
from solicitacoes.solicitacao import SolicitacaoCompra


# Colunas principais da tabela de solicitações.
_COLUNAS = (
    "SELECT numero, unidade, solicitante, supervisor, status "
    "FROM solicitacoes"
)


# Retorna o próximo número disponível.
def proximo_numero():
    ano = str(date.today().year)

    with conectar() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                "SELECT MAX(numero) FROM solicitacoes "
                "WHERE numero LIKE %s",
                (ano + "-%",)
            )
            ultimo = cursor.fetchone()[0]

    if ultimo is None:
        sequencia = 1
    else:
        sequencia = int(ultimo.split("-")[1]) + 1

    return ano + "-" + str(sequencia).zfill(4)


# Monta o objeto com os dados do banco.
def _montar(cursor, linha):

    cursor.execute(
        "SELECT codigo, nome, quantidade FROM solicitacao_itens "
        "WHERE numero = %s ORDER BY ordem",
        (linha["numero"],)
    )
    itens = cursor.fetchall()

    cursor.execute(
        "SELECT status, quem, nota FROM solicitacao_historico "
        "WHERE numero = %s ORDER BY ordem",
        (linha["numero"],)
    )
    historico = cursor.fetchall()

    return SolicitacaoCompra.do_banco(
        linha, itens, historico
    )


# Busca uma solicitação pelo número.
# Se não encontrar, devolve None.
def buscar(numero):

    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:

            cursor.execute(
                _COLUNAS + " WHERE numero = %s",
                (numero,)
            )

            linha = cursor.fetchone()

            if linha is None:
                return None

            return _montar(cursor, linha)


# Lista todas as solicitações.
def listar():

    pedidos = []

    with conectar() as conexao:
        with conexao.cursor(dictionary=True) as cursor:

            cursor.execute(
                _COLUNAS + " ORDER BY numero DESC"
            )

            linhas = cursor.fetchall()

            for linha in linhas:
                pedidos.append(_montar(cursor, linha))

    return pedidos


# Grava somente as linhas novas do histórico.
def _gravar_historico(cursor, pedido, ja_gravadas):

    for posicao in range(
        ja_gravadas, len(pedido.historico)
    ):
        h = pedido.historico[posicao]

        cursor.execute(
            "INSERT INTO solicitacao_historico "
            "(numero, ordem, status, quem, nota) "
            "VALUES (%s, %s, %s, %s, %s)",
            (
                pedido.numero,
                posicao + 1,
                h["status"],
                h["quem"],
                h["nota"]
            )
        )


# Salva uma solicitação nova, seus itens e seu histórico.
def salvar(pedido):

    with conectar() as conexao:
        with conexao.cursor() as cursor:

            cursor.execute(
                "INSERT INTO solicitacoes "
                "(numero, unidade, solicitante, supervisor, status) "
                "VALUES (%s, %s, %s, %s, %s)",
                (
                    pedido.numero,
                    pedido.unidade,
                    pedido.solicitante,
                    pedido.supervisor,
                    pedido.status
                )
            )

            for posicao, item in enumerate(pedido.itens):

                cursor.execute(
                    "INSERT INTO solicitacao_itens "
                    "(numero, ordem, codigo, nome, quantidade) "
                    "VALUES (%s, %s, %s, %s, %s)",
                    (
                        pedido.numero,
                        posicao + 1,
                        item["codigo"],
                        item["nome"],
                        item["quantidade"]
                    )
                )

            _gravar_historico(cursor, pedido, 0)

        # Confirma todos os INSERTs juntos.
        conexao.commit()


# Atualiza o status e grava somente o histórico novo.
def atualizar(pedido):

    with conectar() as conexao:
        with conexao.cursor() as cursor:

            # Atualiza o status da solicitação.
            cursor.execute(
                "UPDATE solicitacoes SET status = %s "
                "WHERE numero = %s",
                (pedido.status, pedido.numero)
            )

            # Conta o histórico que já está salvo.
            cursor.execute(
                "SELECT COUNT(*) FROM solicitacao_historico "
                "WHERE numero = %s",
                (pedido.numero,)
            )

            ja_gravadas = cursor.fetchone()[0]

            # Grava apenas as novas linhas.
            _gravar_historico(
                cursor, pedido, ja_gravadas
            )

        # Confirma as alterações.
        conexao.commit()

