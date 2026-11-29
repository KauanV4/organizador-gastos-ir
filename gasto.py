from dataclasses import dataclass, asdict
from datetime import datetime

CATEGORIAS = ["saude", "educacao", "alimentacao", "lazer", "outros"]
FORMATO_DATA = "%Y-%m-%d"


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

        # Validação da descrição

        if not isinstance(self.descricao, str) or self.descricao.strip() == "":
            raise ValueError("descrição não pode ser vazia")

        # Validação do valor

        if not isinstance(self.valor, (int, float)) or self.valor <= 0:
            raise ValueError("valor precisa ser maior que zero")

        # Validação da categoria

        if self.categoria not in CATEGORIAS:
            raise ValueError("categoria invalida")
        if self.categoria in ["saude", "educacao"]:
            if not self.documento_prestador:
                raise ValueError("documento de prestador obrigatório")

        # Validação de pagamentos

        formas_validas = ["cartao", "pix", "boleto", "dinheiro"]
        if self.forma_de_pagamento not in formas_validas:
            raise ValueError("forma de pagamento invalida")

        # Validação da data

        try:
            datetime.strptime(self.data, FORMATO_DATA)
        except (ValueError, TypeError):
            raise ValueError("data invalida, digite o formato AAAA-MM-DD")

        # Normalização do beneficiário

        self.beneficiario = self.beneficiario.strip().lower() or "titular"

    @property
    def ano(self):
        return datetime.strptime(self.data, FORMATO_DATA).year

    @property
    def dedutivel(self):
        if self.categoria in ["saude", "educacao"]:
            return True
        else:
            return False

    @property
    def conta_para_ir(self):
        if self.dedutivel and self.comprovante:
            return True
        return False

    @classmethod
    def from_dict(cls, d):
        return cls(**d)

    def to_dict(self):
        return asdict(self)