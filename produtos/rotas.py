

from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import UsuarioAtual
from produtos import servico

router = APIRouter(prefix="/produtos", tags=["Produtos e estoque"])


# O formato do que chega na entrada e na saída
class QuantidadeEntrada(BaseModel):
    quantidade: int


@router.get("", summary="Listar o estoque")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)


# Entrada de estoque: a rota só repassa para o serviço
@router.post("/{codigo}/entrada", summary="Dar entrada no estoque (almoxarifado)")
def entrada(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.entrada(quem, codigo, dados.quantidade)


# Saída de estoque: a rota só repassa para o serviço
@router.post("/{codigo}/saida", summary="Dar saída do estoque (almoxarifado)")
def saida(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.saida(quem, codigo, dados.quantidade)
