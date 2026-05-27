def limpar_cpf(cpf_sujo):
    """
    Remove pontos e traços de um CPF digitado,
    deixando só os dígitos numéricos.
    Retorna uma string contendo apenas números.
    """
    cpf_limpo = ""
    for caractere in cpf_sujo:
        if caractere.isdigit():  # ignora tudo q não for nº
            cpf_limpo += caractere
    return cpf_limpo


def validar_cpf(cpf_cru):
    """
    Verifica se um CPF é válido checando se,
    após a limpeza, ele possui exatamente 11 dígitos.
    Retorna True se válido, False caso contrário.
    """
    cpf = limpar_cpf(cpf_cru)
    if len(cpf) == 11:  # cpf sempre tem 11 dígitos
        return True
    return False


def validar_texto(texto, tamanho_max):
    """
    Checa se um texto não está vazio e respeita
    o limite máximo de caracteres informado.
    Retorna True se o texto for válido.
    """
    texto = texto.strip()  # remove espaços das bordas
    if texto == "":
        return False
    if len(texto) > tamanho_max:
        return False
    return True


def transformar_em_numero(texto_usuario):
    """
    Tenta converter uma string em float de forma segura.
    Se a conversão falhar (ex: o usuário digitou uma letra),
    retorna -1.0 como sinal de erro em vez de travar o programa.
    """
    try:
        numero = float(texto_usuario)
        return numero
    except ValueError:  # captura erro de conversão inválida
        return -1.0