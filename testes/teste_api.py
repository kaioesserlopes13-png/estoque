# testes/teste_api.py — chama a API como o front vai chamar, sem abrir o navegador
import sys
import os

# Garante que o Python encontre o arquivo main.py na pasta raiz
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from main import app

api = TestClient(app)


# Faz o login, valida se deu certo e devolve o cabeçalho com o token
def entrar(matricula: str) -> dict:
    resposta = api.post("/auth/login", json={"matricula": matricula, "senha": "senai123"})
    assert resposta.status_code == 200, f"Erro ao logar {matricula}: {resposta.text}"
    return {"Authorization": "Bearer " + resposta.json()["token"]}


print("Saúde:", api.get("/saude").json())

print("\n=== Login ===")
r = api.post("/auth/login", json={"matricula": "1001", "senha": "errada"})
print("Login inválido:", r.status_code, r.json().get("detail"))

ana = entrar("1001")
bruno = entrar("1002")
carla = entrar("1003")

print("Usuário logado:", api.get("/auth/eu", headers=ana).json().get("nome"))
print("Sem token:", api.get("/produtos").status_code)

print("\n=== Estoque ===")
r_ana = api.post("/produtos/P002/entrada", json={"quantidade": 5}, headers=ana)
print("Ana dá entrada (esperado 403):", r_ana.status_code)

r_carla = api.post("/produtos/P002/entrada", json={"quantidade": 5}, headers=carla)
print("Carla dá entrada:", r_carla.status_code, r_carla.json().get("quantidade"))

r_saida = api.post("/produtos/P003/saida", json={"quantidade": 1}, headers=carla)
print("Saída sem saldo:", r_saida.status_code, r_saida.json().get("detail"))

print("\n=== Solicitação ===")
r_pedido = api.post("/pedidos", json={"itens": [{"codigo": "P003", "quantidade": 10}]}, headers=ana)
dados_pedido = r_pedido.json()
numero_pedido = dados_pedido.get("numero")
print("Ana abre:", r_pedido.status_code, numero_pedido, dados_pedido.get("status"))

if numero_pedido:
    r = api.patch(f"/pedidos/{numero_pedido}/aprovar", headers=carla)
    print("Carla aprova (esperado erro):", r.status_code, r.json().get("detail"))

    r = api.patch(f"/pedidos/{numero_pedido}/aprovar", headers=bruno)
    print("Bruno aprova:", r.status_code, r.json().get("status"))

    r = api.patch(f"/pedidos/{numero_pedido}/avancar", headers=carla)
    print("Carla avança:", r.status_code, r.json().get("status"))
else:
    print("Erro ao criar pedido:", dados_pedido)

print("Pedido que não existe:", api.get("/pedidos/2026-0099", headers=ana).status_code)


