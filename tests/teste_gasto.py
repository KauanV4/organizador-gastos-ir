from gasto import Gasto
import pytest


def test_descricao():
    with pytest.raises(ValueError):
        Gasto("choco", -10, "alimentacao", "pix", "2025-03-11")


def test_categoria():
    with pytest.raises(ValueError):
        Gasto("carro", 100.0, "transporte", "pix", "2025-03-05")


def test_documento():
    with pytest.raises(ValueError):
        Gasto("medico", 100.0, "saude", "pix", "2026-05-05")


def test_pagamento():
    with pytest.raises(ValueError):
        Gasto("agua", 200.0, "alimentacao", "fiado", "2025-04-04")


def test_educacao_sem_comprovante_nao_conta_para_ir(novo_gasto):
    assert novo_gasto(comprovante=False).conta_para_ir is False


def test_geral_sem_comp(novo_gasto):
    assert novo_gasto(comprovante=False).conta_para_ir is False


def test_beneficiario_normalizado(novo_gasto):
    gasto = novo_gasto(beneficiario="")
    assert gasto.beneficiario == "titular"
