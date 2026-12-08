from gasto import Gasto, CATEGORIAS

LIMITE_EDUCACAO = 3561.50        # por pessoa
DEDUCAO_DEPENDENTE = 2275.08     # por dependente
SIMPLIFICADO_PERCENTUAL = 0.20
SIMPLIFICADO_TETO = 16754.34
#Molde da classe 
class RegistroGastos:
    def __init__(self):
        self.gastos = []
        self.dependentes = []

    #Metodo para criar o dependente com tratamento de erros
    def adicionar_dependente(self,nome):
        if not isinstance(nome, str):
            raise ValueError("nome invalido")
        nome = nome.strip().lower()
        if not nome.replace(" ", "").isalpha():
         raise ValueError("O nome deve conter apenas letras.")
        if nome == "titular" or nome == "":
            raise ValueError("nome indisponivel")
        if nome in self.dependentes:
            raise ValueError("nome já existe")
        self.dependentes.append(nome)

    #Similar ao adicionar_dependente porém com gastos
    def adicionar_gasto(self, gasto):
        beneficiario = gasto.beneficiario
        beneficiario = beneficiario.strip().lower()
        if beneficiario != "titular" and beneficiario not in self.dependentes:
            raise ValueError("beneficiário não cadastrado")
        self.gastos.append(gasto)


    #Retorna uma lista de todos os gastos de um ano
    def gastos_do_ano(self,ano):
        gasto_anual = []
        for gasto in self.gastos:
            if gasto.ano == ano:
                gasto_anual.append(gasto)
        return gasto_anual


    #retorna um dicionario com o total de cada categoria de gasto
    def total_por_categoria(self,ano):
        totais = {}
        for categoria in CATEGORIAS:
            totais[categoria] = 0
        for gasto in self.gastos_do_ano(ano):
            totais[gasto.categoria] += gasto.valor
        return totais

    #Retorna gastos que não possuem comprovante
    def gastos_sem_comprovante(self,ano):
        gastos_sem_comp = []
        for gasto in self.gastos_do_ano(ano):
            if gasto.categoria in ["saude", "educacao"] and not gasto.comprovante:
                gastos_sem_comp.append(gasto)
        return gastos_sem_comp
    #Retorna o valor total de gastos em saúde
    def deducao_saude(self,ano):
        total_saude = 0
        for gasto in self.gastos_do_ano(ano):
            if gasto.categoria == "saude" and gasto.conta_para_ir:
                total_saude += gasto.valor
        return total_saude

    
    #Retorna o valor total de cada pessoa na categoria educação
    def educacao_por_pessoa(self, ano):
        por_pessoa = {}

        for gasto in self.gastos_do_ano(ano):
            if gasto.categoria == "educacao" and gasto.conta_para_ir:
                beneficiario = gasto.beneficiario

                if beneficiario not in por_pessoa:
                    por_pessoa[beneficiario] = {
                        "gasto": 0,
                        "dedutivel": 0
                    }

                por_pessoa[beneficiario]["gasto"] += gasto.valor

                por_pessoa[beneficiario]["dedutivel"] = min(
                    por_pessoa[beneficiario]["gasto"],
                    LIMITE_EDUCACAO
                )

        return por_pessoa

    #DEDUCAO_DEPENDENTE vezes o número de dependentes
    def deducao_dependentes(self,ano):
        return len(self.dependentes) * DEDUCAO_DEPENDENTE

    #Devolve um resumo em dicionario do imposto de renda
    def resumo_ir(self, ano, renda_anual):
        if renda_anual <= 0:
            raise ValueError("renda invalida")
        educacao = self.educacao_por_pessoa(ano)
        total_educacao = 0
        for beneficiario in educacao:
            total_educacao += educacao[beneficiario]["dedutivel"]

        saude = self.deducao_saude(ano)
        dependentes = self.deducao_dependentes(ano)
        total_completo = saude + total_educacao + dependentes
        total_simplificado = min(renda_anual * SIMPLIFICADO_PERCENTUAL, SIMPLIFICADO_TETO)
        if total_completo > total_simplificado:
            modelo_vantajoso = "completo"
        else: modelo_vantajoso = "simplificado"
        return {"saude": saude,
                 "educacao": total_educacao,
                 "dependentes": dependentes,
                 "total_simplificado": total_simplificado, 
                 "total_completo": total_completo,
                   "modelo_vantajoso": modelo_vantajoso, 
                   "diferenca": abs(total_simplificado - total_completo)}
