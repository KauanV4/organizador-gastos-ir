from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class Gasto:
    descricao: str
    valor: float
    categoria: str
    forma_de_pagamento: str
    data: str
    beneficiario: str = "titular"
    documento_prestador: str = ""
    comprovante: bool = True

    def __post_init__(self):
        #Validação da descrição
        if not isinstance(self.descricao, str) or self.descricao == "":
            raise ValueError ("descrição não pode ser vazia")
        #Validação do valor
        if not isinstance(self.valor, float) or self.valor <= 0:
            raise ValueError("valor precisa ser maior que zero")
        #Validação da categoria
        categoria_validas =  {"saude", "alimentacao", "lazer", "educaçao", "outros"}
        if self.categoria not in categoria_validas:
            raise ValueError ("categoria invalida")
        if self.categoria in ["saude", "educacao"]:
            if not self.documento_prestador:
                raise ValueError("documento de prestador obrigatório")
        #Validação de pagamentos
        formas_validas = ["cartao", "pix", "boleto", "dinheiro"]
        if self.forma_de_pagamento not in formas_validas:
            raise ValueError("forma de pagamento invalida")
        #Validação da data
        try:
         datetime.strptime(self.data, "%d/@m/@Y")
        except ValueError:
            raise ValueError("data invalida, digite o formato AAAA-MM-DD")

    @property
    def ano(self):
        data = datetime.strptime(self.data, "%Y,%m,%d")
        return data.year

    def dedutivel(self):
        if self.categoria in ["saude", "educacao"]:
            return True
        else:
            return False

    def conta_para_ir(self):
        if self.dedutivel and self.comprovante:
            return True
        return False


@classmethod
def from_dict(cls, d):
    return cls(**d)

def to_dict(self):
    return asdict(self)