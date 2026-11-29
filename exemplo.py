# ===== DIAGNÓSTICO (apague depois de resolver) =====
import gasto
import registro as _registro

print("Arquivo gasto.py carregado:", gasto.__file__)
print("Gasto tem from_dict?", hasattr(gasto.Gasto, "from_dict"))
print("Gasto tem to_dict?", hasattr(gasto.Gasto, "to_dict"))
print("Classes em registro.py:", [n for n, o in vars(_registro).items() if isinstance(o, type)])

print("Linhas do gasto.py com from_dict/to_dict (repr mostra os espaços):")
with open(gasto.__file__, encoding="utf-8") as arquivo:
    for numero, linha in enumerate(arquivo, 1):
        if "from_dict" in linha or "to_dict" in linha:
            print(" ", numero, repr(linha))
print("=" * 50)
# ===================================================

from gasto import Gasto
from registro import RegistroGastos

dados = [
    {"descricao": "Consulta dermatologista", "valor": 350.00, "categoria": "saude",
     "forma_de_pagamento": "cartao", "data": "2025-03-10", "beneficiario": "titular",
     "documento_prestador": "12345678909", "comprovante": True},
    {"descricao": "Dentista (sem recibo)", "valor": 600.00, "categoria": "saude",
     "forma_de_pagamento": "cartao", "data": "2025-05-15", "beneficiario": "titular",
     "documento_prestador": "12345678000190", "comprovante": False},
    {"descricao": "Mensalidade faculdade", "valor": 3000.00, "categoria": "educacao",
     "forma_de_pagamento": "boleto", "data": "2025-06-05", "beneficiario": "titular",
     "documento_prestador": "98765432000110", "comprovante": True},
    {"descricao": "Escola da Ana", "valor": 2400.00, "categoria": "educacao",
     "forma_de_pagamento": "boleto", "data": "2025-08-10", "beneficiario": "ana",
     "documento_prestador": "11222333000144", "comprovante": True},
    {"descricao": "Supermercado", "valor": 850.00, "categoria": "alimentacao",
     "forma_de_pagamento": "cartao", "data": "2025-09-20", "beneficiario": "titular",
     "documento_prestador": "", "comprovante": True},
]

gastos = [Gasto.from_dict(d) for d in dados]

# gasto inválido: saúde sem documento do prestador
invalido = {"descricao": "Farmácia", "valor": 90.00, "categoria": "saude",
            "forma_de_pagamento": "pix", "data": "2025-10-01", "beneficiario": "titular",
            "documento_prestador": "", "comprovante": True}
try:
    Gasto.from_dict(invalido)
except ValueError as erro:
    print(f"Erro tratado: {erro}")

for g in gastos:
    print(f"{g.descricao}: R$ {g.valor:.2f} | ano {g.ano} | conta para IR: {g.conta_para_ir}")

# registro
registro = RegistroGastos()
registro.adicionar_dependente("Ana")
for g in gastos:
    registro.adicionar_gasto(g)

registro.adicionar_gasto(Gasto.from_dict({
    "descricao": "Faculdade 2º semestre", "valor": 1500.00, "categoria": "educacao",
    "forma_de_pagamento": "boleto", "data": "2025-11-05", "beneficiario": "titular",
    "documento_prestador": "98765432000110", "comprovante": True}))

# beneficiário que não existe
try:
    registro.adicionar_gasto(Gasto.from_dict({
        "descricao": "Curso", "valor": 500.00, "categoria": "educacao",
        "forma_de_pagamento": "pix", "data": "2025-02-01", "beneficiario": "pedro",
        "documento_prestador": "98765432000110", "comprovante": True}))
except ValueError as erro:
    print(f"Erro tratado: {erro}")

print("\nPor categoria:")
for categoria, total in registro.total_por_categoria(2025).items():
    if total > 0:
        print(f"  {categoria:<12} R$ {total:.2f}")

print("\nEducação por pessoa:")
for pessoa, v in registro.educacao_por_pessoa(2025).items():
    print(f"  {pessoa:<8} gastou R$ {v['gasto']:.2f} -> deduz R$ {v['dedutivel']:.2f}")

print("\nSem comprovante:", [g.descricao for g in registro.gastos_sem_comprovante(2025)])

r = registro.resumo_ir(2025, 40000)
print(f"\nSaúde: R$ {r['saude']:.2f} | Educação: R$ {r['educacao']:.2f} | Dependentes: R$ {r['dependentes']:.2f}")
print(f"Completo: R$ {r['total_completo']:.2f} | Simplificado: R$ {r['total_simplificado']:.2f}")
print(f"Mais vantajoso: {r['modelo_vantajoso']} (diferença de R$ {r['diferenca']:.2f})")