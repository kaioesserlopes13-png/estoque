

 

from fastapi import FastAPI

 

from produtos import rotas as rotas_produtos

from solicitacoes import rotas as rotas_solicitacoes

from usuarios import rotas as rotas_usuarios

 
app = FastAPI(title="API do Almoxarifado — Empresa A")

 

app.include_router(rotas_usuarios.router)

app.include_router(rotas_produtos.router)

app.include_router(rotas_solicitacoes.router)

 

 

@app.get("/saude", tags=["Infra"], summary="A API está de pé?")

def saude():

    return {"status": "ok"}
