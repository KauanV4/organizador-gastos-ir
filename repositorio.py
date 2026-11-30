import json
import os

from gasto import Gasto
from registro import RegistroGastos

ARQUIVO = "dados.json"


def salvar(registro,caminho=ARQUIVO):
    dados= {"dependentes": registro.dependentes,
            "gastos": [g.to_dict() for g in registro.gastos]}

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)



def carregar(caminho=ARQUIVO):
    if not os.path.exists(caminho):
        return RegistroGastos()

    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        registro = RegistroGastos()
        for nome in dados["dependentes"]:
            registro.adicionar_dependente(nome)


        for g in dados["gastos"]:
            gasto = Gasto.from_dict(g)
            registro.adicionar_gasto(gasto)

        return registro

    except (json.JSONDecodeError, KeyError, TypeError):
        raise ValueError("Arquivo de dados corrompido.")