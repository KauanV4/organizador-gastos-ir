import pytest

from gasto import Gasto
from registro import RegistroGastos


@pytest.fixture
def novo_gasto():
    def criar(**mudancas):
        dados = {
            "descricao": "Consulta",
            "valor": 350.0,
            "categoria": "educacao",
            "forma_de_pagamento": "pix",
            "data": "2025-03-10",
            "documento_prestador": "12345678909",
        }
        dados.update(mudancas)
        return Gasto(**dados)

    return criar


@pytest.fixture
def registro():
    r = RegistroGastos()
    r.adicionar_dependente("Ana")

    gastos = [
        Gasto("Consulta médica", 350.0, "saude", "pix", "2025-03-10",
              documento_prestador="12345678909", comprovante=True),
        Gasto("Dentista (sem recibo)", 600.0, "saude", "pix", "2025-04-10",
              documento_prestador="12345678909", comprovante=False),
        Gasto("Escola do titular", 4500.0, "educacao", "boleto", "2025-02-10",
              documento_prestador="12345678909", beneficiario="titular"),
        Gasto("Escola da Ana", 2400.0, "educacao", "boleto", "2025-02-10",
              documento_prestador="12345678909", beneficiario="ana"),
        Gasto("Mercado", 850.0, "alimentacao", "cartao", "2025-06-10"),
        Gasto("Consulta em 2026", 100.0, "saude", "pix", "2026-01-10",
              documento_prestador="12345678909"),
    ]

    for gasto in gastos:
        r.adicionar_gasto(gasto)

    return r
