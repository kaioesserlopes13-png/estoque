
# usuarios/rotas.py — entrar, ver quem sou e sair
# A rota recebe, chama o serviço e devolve.

from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import Token, UsuarioAtual
from usuarios import servico

router = APIRouter(
    prefix="/auth",
    tags=["Login"]
)


# O formato do que chega no login
class LoginEntrada(BaseModel):
    matricula: str
    senha: str


# Entrar no sistema
@router.post("/login", summary="Entrar no sistema")
def entrar(dados: LoginEntrada):
    return servico.entrar(dados.matricula, dados.senha)


# Ver quem está logado
@router.get("/eu", summary="Quem está logado")
def eu(quem: UsuarioAtual):
    return quem.para_dicionario()


# Sair do sistema
@router.post("/sair", summary="Sair do sistema")
def sair(quem: UsuarioAtual, credencial: Token):
    return servico.sair(credencial.credentials)
