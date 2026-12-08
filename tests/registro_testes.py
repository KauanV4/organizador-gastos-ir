import pytest

from gasto import Gasto
from registro import RegistroGastos


# ---------- dependentes ----------

def test_dependente_e_normalizado():
    r = RegistroGastos()
    r.adicionar_dependente("  Joao ")
    assert r.dependentes == ["joao"]


def test_dependente_duplicado_levanta_erro(registro):
    with pytest.raises(ValueError):
        registro.adicionar_dependente("ANA")


@pytest.mark.parametrize("nome", ["", "   ", "titular", "TITULAR", 123])
def test_dependente_invalido_levanta_erro(nome):
    with pytest.raises(ValueError):
        RegistroGastos().adicionar_dependente(nome)


# ---------- gastos ----------

def test_gasto_de_beneficiario_nao_cadastrado_levanta_erro(registro, novo_gasto):
    with pytest.raises(ValueError):
        registro.adicionar_gasto(novo_gasto(beneficiario="pedro"))


def test_gasto_de_dependente_cadastrado_e_aceito(registro, novo_gasto):
    antes = len(registro.gastos)
    registro.adicionar_gasto(novo_gasto(beneficiario="Ana"))
    assert len(registro.gastos) == antes + 1


def test_gastos_do_ano_separa_por_ano(registro):
    assert len(registro.gastos_do_ano(2025)) == 5
    assert len(registro.gastos_do_ano(2026)) == 1
    assert registro.gastos_do_ano(1999) == []


def test_total_por_categoria(registro):
    totais = registro.total_por_categoria(2025)
    assert totais["saude"] == pytest.approx(950.0)       # 350 + 600
    assert totais["educacao"] == pytest.approx(6900.0)   # 4500 + 2400
    assert totais["alimentacao"] == pytest.approx(850.0)
    assert totais["lazer"] == 0
    assert totais["outros"] == 0


def test_gastos_sem_comprovante(registro):
    sem_comprovante = registro.gastos_sem_comprovante(2025)
    assert len(sem_comprovante) == 1
    assert sem_comprovante[0].descricao == "Dentista (sem recibo)"


# ---------- deduções ----------

def test_saude_ignora_gasto_sem_comprovante(registro):
    assert registro.deducao_saude(2025) == pytest.approx(350.0)


def test_saude_nao_tem_limite():
    r = RegistroGastos()
    r.adicionar_gasto(Gasto("Cirurgia", 50000.0, "saude", "boleto", "2025-05-01",
                            documento_prestador="12345678000190"))
    assert r.deducao_saude(2025) == pytest.approx(50000.0)


def test_educacao_do_titular_respeita_o_limite(registro):
    titular = registro.educacao_por_pessoa(2025)["titular"]
    assert titular["gasto"] == pytest.approx(4500.0)
    assert titular["dedutivel"] == pytest.approx(3561.50)


def test_educacao_do_dependente_tem_limite_proprio(registro):
    ana = registro.educacao_por_pessoa(2025)["ana"]
    assert ana["gasto"] == pytest.approx(2400.0)
    assert ana["dedutivel"] == pytest.approx(2400.0)


def test_educacao_sem_comprovante_fica_fora(registro, novo_gasto):
    registro.adicionar_gasto(novo_gasto(categoria="educacao", valor=1000.0,
                                        data="2025-10-10", comprovante=False))
    titular = registro.educacao_por_pessoa(2025)["titular"]
    assert titular["gasto"] == pytest.approx(4500.0)   # continua sem os 1000


@pytest.mark.parametrize("nomes, esperado", [
    ([], 0),
    (["ana"], 2275.08),
    (["ana", "joao"], 4550.16),
])
def test_deducao_dependentes(nomes, esperado):
    r = RegistroGastos()
    for nome in nomes:
        r.adicionar_dependente(nome)
    assert r.deducao_dependentes(2025) == pytest.approx(esperado)


# ---------- função resumo_ir ----------

def test_resumo_quando_o_completo_vence(registro):
    r = registro.resumo_ir(2025, 40000)
    assert r["saude"] == pytest.approx(350.0)
    assert r["educacao"] == pytest.approx(5961.50)
    assert r["dependentes"] == pytest.approx(2275.08)
    assert r["total_completo"] == pytest.approx(8586.58)
    assert r["total_simplificado"] == pytest.approx(8000.0)
    assert r["modelo_vantajoso"] == "completo"
    assert r["diferenca"] == pytest.approx(586.58)


def test_resumo_quando_o_simplificado_vence(registro):
    r = registro.resumo_ir(2025, 100000)
    assert r["total_simplificado"] == pytest.approx(16754.34)
    assert r["modelo_vantajoso"] == "simplificado"
    assert r["diferenca"] == pytest.approx(8167.76)


def test_simplificado_respeita_o_teto(registro):
    assert registro.resumo_ir(2025, 500000)["total_simplificado"] == pytest.approx(16754.34)


@pytest.mark.parametrize("renda", [0, -1, -40000])
def test_renda_invalida_levanta_erro(registro, renda):
    with pytest.raises(ValueError):
        registro.resumo_ir(2025, renda)
