from datetime import timedelta

import pytest

from core.security import criar_token

REGISTO = {"nome": "manu", "nome_utilizador":"manu_84", "email": "manu@gmail.com", "password": "Segredo123#"}

def registo(client):
    return client.post("/auth/registo", json=REGISTO)

def login(client, password=REGISTO["password"], nome_utilizador=REGISTO["nome_utilizador"]):
    return client.post("/auth/login", data={"username": nome_utilizador, "password": password})

def registar_e_login(client):
    registo(client)
    return login(client).json()

def cabecalho(token):
    return {"Authorization": f"Bearer {token}"}

# testes ao registo (api)

def test_registo_da_201_sem_mostrar_password(client):
    resposta = registo(client)

    assert resposta.status_code == 201
    assert "password" not in resposta.json()
    assert "password_hash" not in resposta.json()

def test_registo_duplicado_da_409(client):
    registo(client)

    assert registo(client).status_code == 409

@pytest.mark.parametrize("campo, valor", [
    ("email", "isto-nao-e-email"), ("password", "123")
])
def test_registo_invalido_da_422(client, campo, valor):
    assert client.post("/auth/registo", json={**REGISTO, campo:valor}).status_code == 422

# testes ao login (api)

def test_login_devolve_os_dois_tokens(client):
    tokens = registar_e_login(client)

    assert tokens["access_token"] and tokens["refresh_token"]

def test_login_falha_com_a_mesma_mensagem(client):
    registo(client)

    errada = login(client, password="Errada#123")
    inexistente = login(client, nome_utilizador="inexistente_17")

    assert errada.status_code == inexistente.status_code == 401
    assert errada.json() == inexistente.json()

# testes aos tokens (api)

def test_eu_com_token_expirado_da_401(client):
    registo(client)
    expirado = criar_token(1, "access", timedelta(seconds=-1))

    assert client.get("/auth/eu", headers=cabecalho(expirado)).status_code == 401

# testes ao refresh

def test_refresh_da_novos_tokens(client):
    tokens = registar_e_login(client)

    resposta = client.post("/auth/refresh", json={"refresh_token":tokens["refresh_token"]})

    assert resposta.status_code == 200
    assert resposta.json()["access_token"]

def test_access_token_nao_serve_de_refresh_e_vice_versa(client):
    tokens = registar_e_login(client)

    resposta = client.post("/auth/refresh", json={"refresh_token":tokens["access_token"]})
    resposta_1 = client.get("/auth/eu", headers=cabecalho(tokens["refresh_token"]))

    assert resposta.status_code == 401
    assert resposta_1.status_code == 401