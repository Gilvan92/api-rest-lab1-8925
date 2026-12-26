import pytest
from app import app

def test_health():
    client = app.test_client()
    resposta = client.get("/health")

    assert resposta.status_code == 200
    dados = resposta.get_json()
    assert dados["status"] == "ok"
    assert dados["device_id"] == "0000"

def test_atualizar_cliente():
    client = app.test_client()
    resposta = client.put(
        "/clientes/99",
        json={"nome": "Gilvan"}
    )

    assert resposta.status_code == 200
    dados = resposta.get_json()
    assert dados["nome"] == "Gilvan"
    assert dados["id"] == 99
    assert dados["device_id"] == "8925"

def test_atualizar_cliente_sem_nome():
    client = app.test_client()
    resposta = client.put(
        "/clientes/99",
        json={"idade": 30}
    )

    assert resposta.status_code == 400
    dados = resposta.get_json()
    assert dados["device_id"] == "8925"
