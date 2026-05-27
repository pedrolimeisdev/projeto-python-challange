# simulacao_apis.py
# simula as integrações c/ waze, smartwatch e ações manuais
# como não temos api real, usei random pra imitar as respostas

import random

KM_MINIMO_PARA_BONUS = 10  # percurso mínimo pra direção contar


def buscar_dados_waze(cpf):
    """
    Simula a conexão com a API do Waze usando o CPF do usuário.
    Retorna um dicionário com o veículo usado,
    os km rodados e o estilo de condução do motorista.
    Retorna None se a conexão falhar.
    """
    veiculo = random.choice(["carro", "moto"])
    km_rodados = random.randint(5, 30)
    estilo = random.choice(["prudente", "moderado", "agressivo"])

    dados = {
        "veiculo": veiculo,
        "km": km_rodados,
        "direcao": estilo
    }
    return dados


def calcular_pontos_waze(veiculo, km, direcao):
    """
    Calcula os pontos ganhos com base nos dados recebidos do Waze.
    Regras:
      - Direção agressiva: zero pontos, independente da distância.
      - Percurso menor que KM_MINIMO_PARA_BONUS: zero pontos.
      - Taxa base: 0.1 ponto por km rodado.
      - Bônus de +0.50 pt por direção prudente no percurso completo.
      - Bônus de +0.20 pt por uso de moto (menor emissão).
    Retorna o total de pontos arredondado em 2 casas decimais.
    """
    if direcao == "agressivo":  # zera tudo na hora
        return 0.0

    if km < KM_MINIMO_PARA_BONUS:  # percurso insuf. p/ pontuar
        return 0.0

    pontos = km * 0.1  # taxa base por km

    if direcao == "prudente":
        pontos += 0.50  # bônus por manter a calma no percurso

    if veiculo == "moto":
        pontos += 0.20  # bônus de sustentabilidade

    return round(pontos, 2)


def obter_pontos_acao_fixa(opcao_acao):
    """
    Retorna os dados de uma ação sustentável manual escolhida pelo usuário.
    Consulta uma tabela interna de ações e seus valores em pontos,
    e simula a verificação da IA da SoulUp sobre a foto enviada
    (aprovada em ~66% dos casos, rejeitada em ~33%).
    Retorna uma tupla (nome_da_acao, pontos, foi_aprovada).
    Se a opção não existir, retorna (None, 0.0, False).
    """
    tabela_pontos = {
        1: ("Reciclagem de plástico", 3.0),
        2: ("Reciclagem de papel",    2.5),
        3: ("Uso de transporte público", 4.0),
        4: ("Carona solidária",       3.5)
    }

    if opcao_acao not in tabela_pontos:  # opção fora do intervalo
        return None, 0.0, False

    nome_acao, pontos = tabela_pontos[opcao_acao]

    ia_aprovou = random.choice([True, True, False])  # simula análise da foto

    return nome_acao, pontos, ia_aprovou


def buscar_dados_smartwatch():
    """
    Simula a sincronização com um smartwatch,
    gerando um número aleatório de passos entre 2000 e 15000.
    Converte os passos em km (1000 passos ≈ 0.75 km)
    e depois em pontos na proporção de 0.5 pt por km.
    Retorna um dicionário com passos, km e pontos ganhos.
    """
    passos = random.randint(2000, 15000)

    km_caminhados = round((passos / 1000) * 0.75, 2)  # conv. passos → km
    pontos_ganhos = round(km_caminhados * 0.5, 2)      # 1 km = 0.5 pt

    resultado = {
        "passos": passos,
        "km": km_caminhados,
        "pontos": pontos_ganhos
    }
    return resultado