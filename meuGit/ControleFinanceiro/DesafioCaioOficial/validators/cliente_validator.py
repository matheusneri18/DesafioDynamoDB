from datetime import datetime
from validate_docbr import CPF

def validar_cpf(cpf: str):

    validador = CPF()

    return validador.validate(cpf)


def validar_maioridade(data_nascimento: str):

    print(f"DATA RECEBIDA: [{data_nascimento}]")

    nascimento = datetime.strptime(
        data_nascimento,
        "%d/%m/%Y"
    )

    hoje = datetime.today()

    idade = (
        hoje.year
        - nascimento.year
        - (
            (hoje.month, hoje.day)
            <
            (nascimento.month, nascimento.day)
        )
    )

    return idade >= 18