from datetime import timedelta

import pytest

from src.core.exceptions import TokenInvalidoError
from src.core.security import hash_password, verify_password, criar_token, ler_token


# passwords e hash

def test_hash_nao_guarda_password_em_texto():
    assert hash_password("Abcdef1#x") != "Abcdef1#x"

def test_password_certa_e_aceite():
    hash_ = hash_password("Abcdef1#x")
    assert verify_password( "Abcdef1#x", hash_)

def test_password_errada_e_recusada():
    hash_ = hash_password("Abcdef1#x")
    assert not verify_password( "Abcdef1#y", hash_)

def test_mesma_password_hash_diferentes():
    assert hash_password("Abcdef1#x") != hash_password("Abcdef1#x")

# tokens

def test_token_devolve_o_id_da_pessoa():
    token = criar_token(84, "access", timedelta(minutes=5))
    assert ler_token(token, "access") == 84

def test_refresh_nao_serve_como_access_e_vice_versa():
    refresh = criar_token(84, "refresh", timedelta(days=1))
    access = criar_token(84, "access", timedelta(minutes=5))

    with pytest.raises(TokenInvalidoError):
        ler_token(refresh, "access")

    with pytest.raises(TokenInvalidoError):
        ler_token(access, "refresh")

def test_token_expirado_e_recusado():
    token = criar_token(84, "access", timedelta(seconds=-1))
    with pytest.raises(TokenInvalidoError):
        ler_token(token, "access")

def test_texto_qualquer_nao_e_token():
    with pytest.raises(TokenInvalidoError):
        ler_token("isto-nao-e-token", "access")

def test_token_adulterado_e_recusado():
    token = criar_token(84, "access", timedelta(minutes=5))
    adulterado = token[:3] + ("AAA" if not token.endswith("AAA") else "BBB")
    with pytest.raises(TokenInvalidoError):
        ler_token(adulterado, "access")

# teste à api

def test_eu_sem_token_da_401(client):
    assert client.get("/auth/eu").status_code == 401

def test_eu_com_token_valido(client, token_de):
    cabecalho = token_de("manu@gmail.com")

    resposta = client.get("/auth/eu", headers=cabecalho)

    assert resposta.status_code == 200
    assert resposta.json()["email"] == "manu@gmail.com"

def test_eu_com_token_lixo_da_401(client):
    resposta = client.get("/auth/eu", headers={"Authorization": "Bearer lixo"})

    assert resposta.status_code == 401