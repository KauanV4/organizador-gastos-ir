from gasto import Gasto
from repositorio import salvar, carregar
#Sistema do menu, arquivo responsável pela execução do programa
def menu():
    try:
        registro = carregar()
    except ValueError as erro:
        print(f"Ocorreu um erro: {erro}")
        return
    
    while True:
        print("\n=== REGISTRO DE GASTOS ===")
        print("1 - Cadastrar dependente")
        print("2 - Adicionar gasto")
        print("3 - Listar gastos")
        print("4 - Resumo do ano")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")
        try:
         if opcao == "0":
            print("Encerrando programa...")
            break
         elif opcao == "1":
             opcao_cadastrar_dependente(registro)
         elif opcao == "2":
             opcao_adicionar_gasto(registro)
         elif opcao == "3":
             opcao_listar_gastos(registro)
         elif opcao == "4":
            resumo_ano(registro)
         else:
            print("Opção inválida")
        except ValueError as erro:
            print(f"Erro: {erro}")


#METODOS QUE ATRIBUEM FUNCIONALIDADE E RETORNO AO INPUT


def opcao_cadastrar_dependente(registro):
    nome = input("Digite o nome do dependente: ")
    registro.adicionar_dependente(nome)
    print("Dependente cadastrado")
    salvar(registro)

def opcao_adicionar_gasto(registro):
    descricao = input("Descrição: ")
    valor = float(input("Valor: ").replace(",", "."))
    categoria = input("Categoria: ")
    forma_de_pagamento = input("Forma de pagamento: ")
    data = input("Data (AAAA-MM-DD): ")
    beneficiario = input("Beneficiário (Enter = titular): ")
    documento_prestador = input("Documento do prestador: ")
    comprovante = input("Tem comprovante? (s/n): ").strip().lower() == "s"

    dados = {"descricao": descricao, 
             "valor": valor,
              "categoria": categoria, 
              "forma_de_pagamento": forma_de_pagamento, 
              "data": data, 
              "beneficiario": beneficiario, 
              "documento_prestador": documento_prestador, 
              "comprovante": comprovante}
    gasto = Gasto.from_dict(dados)
    registro.adicionar_gasto(gasto)
    print("gasto adicionado")
    salvar(registro)

def opcao_listar_gastos(registro):
    ano = int(input("digite o ano: "))
    gastos = registro.gastos_do_ano(ano)
    if not gastos:
        print("Nenhum gasto nesse ano")
    else:
        for gasto in gastos:
            beneficiario = gasto.beneficiario.title()
            print(f"{gasto.descricao} - Beneficiário: {beneficiario} - R$ {gasto.valor:.2f}")


def resumo_ano(registro):
    ano = int(input("digite o ano: "))
    renda_anual = float(input("digite sua renda anual: ").replace(",", "."))

    resumo = registro.resumo_ir(ano, renda_anual)

    print("\n=== RESUMO DO IR ===")
    print(f"Saúde: R$ {resumo['saude']:.2f}")
    print(f"Educação: R$ {resumo['educacao']:.2f}")
    print(f"Dependentes: R$ {resumo['dependentes']:.2f}")
    print(f"Total pelo modelo simplificado: R$ {resumo['total_simplificado']:.2f}")
    print(f"Total pelo modelo completo: R$ {resumo['total_completo']:.2f}")
    print(f"Modelo mais vantajoso: {resumo['modelo_vantajoso']}")
    print(f"Diferença: R$ {resumo['diferenca']:.2f}")


if __name__ == "__main__":
    menu()
