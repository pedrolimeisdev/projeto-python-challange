from utils_validacao import validar_cpf, validar_texto, transformar_em_numero, limpar_cpf
from simulacao_apis import (
    buscar_dados_waze,
    calcular_pontos_waze,
    obter_pontos_acao_fixa,
    buscar_dados_smartwatch
)

# "banco de dados" em memória c/ usuários fictícios pra teste
lista_usuarios = [
    {"nome": "Mariana Costa", "cpf": "12345678901", "pontos": 10.25},
    {"nome": "Rafael Souza",  "cpf": "98765432100", "pontos": 9.42},
    {"nome": "Juliana Melo",  "cpf": "11122233344", "pontos": 6.93},
    {"nome": "Pedro Alves",   "cpf": "55566677788", "pontos": 5.61},
]


def exibir_menu_principal():
    """
    Exibe o menu inicial do sistema com todas as opções disponíveis.
    Não recebe parâmetros e não retorna nada, só imprime na tela.
    """
    print("\n" + "=" * 45)
    print("        🌱  BEM-VINDO AO SOULUP  🌱")
    print("=" * 45)
    print("  [1] Cadastrar novo usuário")
    print("  [2] Registrar atividade sustentável")
    print("  [3] Ver ranking geral")
    print("  [0] Sair")
    print("=" * 45)


def cadastrar_usuario():
    """
    Coleta nome e CPF do usuário via input e realiza o cadastro.
    Valida o nome (não vazio, até 60 chars) e o CPF (11 dígitos).
    Impede cadastros duplicados checando o CPF já existente na lista.
    Adiciona o novo usuário em lista_usuarios com 0 pontos iniciais.
    """
    print("\n--- Cadastro de novo usuário ---")

    nome = input("Qual o seu nome? ").strip().capitalize()
    if not validar_texto(nome, 60):  # nome vazio ou mt longo
        print("Nome inválido. Tenta de novo com um nome de verdade!")
        return

    cpf_digitado = input("Digite seu CPF (só números ou com pontuação): ")
    if not validar_cpf(cpf_digitado):
        print("CPF inválido! Precisa ter 11 dígitos.")
        return

    cpf_limpo = limpar_cpf(cpf_digitado)  # padroniza antes de checar dup.

    for usuario in lista_usuarios:
        if usuario["cpf"] == cpf_limpo:  # cpf já cadastrado
            print(f"Esse CPF já está cadastrado para {usuario['nome']}.")
            return

    novo_usuario = {
        "nome": nome,
        "cpf": cpf_limpo,
        "pontos": 0.0
    }
    lista_usuarios.append(novo_usuario)
    print(f"\nShow! {nome} foi cadastrado(a) com sucesso! 🎉")


def encontrar_usuario(cpf_busca):
    """
    Percorre lista_usuarios procurando um usuário pelo CPF informado.
    O CPF passado é limpo antes da comparação pra aceitar qualquer formato.
    Retorna o dicionário do usuário encontrado ou None se não existir.
    """
    cpf_limpo = limpar_cpf(cpf_busca)
    for usuario in lista_usuarios:
        if usuario["cpf"] == cpf_limpo:
            return usuario
    return None  # nenhum usuário c/ esse cpf


def processar_conexao_api():
    """
    Gerencia o fluxo de registro de atividades sustentáveis.
    Identifica o usuário pelo CPF e apresenta 3 opções de integração:
      [1] Waze: busca dados de km e direção, calcula e adiciona pontos.
      [2] Ação manual: usuário escolhe a ação, a IA simula a validaçao de uma foto supostamente enviada pelo usuário.
      [3] Smartwatch: sincroniza passos e converte em pontos.
    Atualiza os pontos do usuário em lista_usuarios ao final.
    """
    print("\n--- Registrar Atividade ---")
    cpf_digitado = input("Informe seu CPF para identificação: ")

    usuario = encontrar_usuario(cpf_digitado)
    if usuario is None:
        print("Usuário não encontrado. Verifica o CPF ou faz o cadastro primeiro.")
        return

    print(f"\nOlá, {usuario['nome']}! Seus pontos atuais: {usuario['pontos']}")
    print("\nQue tipo de atividade você quer registrar?")
    print("  [1] Dados do Waze (km rodados)")
    print("  [2] Ação manual (reciclagem, transporte público...)")
    print("  [3] Dados do Smartwatch (caminhada/corrida)")

    escolha = input("\nEscolha: ").strip()

    if escolha == "1":
        print("\n🔄 Conectando com o Waze...")
        dados = buscar_dados_waze(usuario["cpf"])

        print(f"✅ Dados recebidos!")
        print(f"   Veículo: {dados['veiculo']}")
        print(f"   Distância: {dados['km']} km")
        print(f"   Estilo de condução: {dados['direcao']}")

        pontos_ganhos = calcular_pontos_waze(dados["veiculo"], dados["km"], dados["direcao"])

        if dados["direcao"] == "agressivo":
            print("🚨 Direção agressiva detectada! Nenhum ponto concedido nesse percurso.")
        elif dados["km"] < 10:  # percurso insuficiente
            print("📏 Percurso muito curto (menos de 10 km). Nenhum ponto concedido dessa vez.")
        else:
            if dados["direcao"] == "prudente":
                print("✅ Direção prudente em um bom percurso! Você ganhou bônus por isso. 👏")
            print(f"\n🏆 Você ganhou {pontos_ganhos} ponto(s) nessa viagem!")

        usuario["pontos"] = round(usuario["pontos"] + pontos_ganhos, 2)

    elif escolha == "2":
        print("\nQue ação você realizou?")
        print("  [1] Reciclagem de plástico  (+3.0 pts)")
        print("  [2] Reciclagem de papel     (+2.5 pts)")
        print("  [3] Transporte público      (+4.0 pts)")
        print("  [4] Carona solidária        (+3.5 pts)")

        opcao_texto = input("\nEscolha a ação: ").strip()
        opcao_numero = transformar_em_numero(opcao_texto)  # converte com segurança

        if opcao_numero == -1.0:  # usuário digitou algo inválido
            print("Isso não é uma opção válida!")
            return

        opcao = int(opcao_numero)
        nome_acao, pontos_da_acao, aprovado = obter_pontos_acao_fixa(opcao)

        if nome_acao is None:  # número fora do intervalo 1-4
            print("Opção inválida. Escolhe um número entre 1 e 4.")
            return

        print(f"\n🤖 A IA Lulpa está analisando sua foto de '{nome_acao}'...")

        if aprovado:
            print("✅ Foto aprovada! Parabéns pela ação! 🌍")
            print(f"🏆 Você ganhou {pontos_da_acao} ponto(s)!")
            usuario["pontos"] = round(usuario["pontos"] + pontos_da_acao, 2)
        else:
            print("❌ Ação reprovada! não foi possível validar está ação.")
            print("   Tente novamente para refazermos a validaçao de sua ação Sustentável!")

    elif escolha == "3":
        print("\n⌚ Buscando dados do smartwatch...")
        dados_watch = buscar_dados_smartwatch()

        print(f"✅ Sincronizado!")
        print(f"   Passos: {dados_watch['passos']}")
        print(f"   Distância: {dados_watch['km']} km")
        print(f"\n🏆 Você ganhou {dados_watch['pontos']} ponto(s) pela caminhada!")
        usuario["pontos"] = round(usuario["pontos"] + dados_watch["pontos"], 2)

    else:
        print("Opção não reconhecida.")
        return

    print(f"\n📊 Total de pontos agora: {usuario['pontos']}")


def exibir_ranking():
    """
    Exibe o ranking geral de todos os usuários cadastrados,
    ordenados do maior para o menor pontuação.
    Usa o algoritmo Bubble Sort manualmente (sem .sort())
    para ordenar uma cópia da lista — a original não é alterada.
    Atribui medalhas 🥇🥈🥉 para os três primeiros colocados.
    """
    if len(lista_usuarios) == 0:
        print("Nenhum usuário cadastrado ainda.")
        return

    ranking = []
    for u in lista_usuarios:
        ranking.append(u.copy())  # cópia pra não mexer na lista original

    tamanho = len(ranking)
    for i in range(tamanho):
        for j in range(0, tamanho - i - 1):  # bubble sort: maior pro menor
            if ranking[j]["pontos"] < ranking[j + 1]["pontos"]:
                temp = ranking[j]          # guarda pra não perder ref.
                ranking[j] = ranking[j + 1]
                ranking[j + 1] = temp

    print("\n" + "=" * 45)
    print("        🏆  RANKING GERAL SOULUP  🏆")
    print("=" * 45)

    posicao = 1
    for usuario in ranking:
        if posicao == 1:
            medalha = "🥇"
        elif posicao == 2:
            medalha = "🥈"
        elif posicao == 3:
            medalha = "🥉"
        else:
            medalha = f"  {posicao}."

        print(f"  {medalha} {usuario['nome']} — {usuario['pontos']} pts")
        posicao += 1

    print("=" * 45)

def main():
    """
    Função principal que inicializa e controla o loop do sistema.
    Exibe o menu repetidamente até o usuário escolher sair (opção 0).
    """
    print("\nCarregando o SoulUp...")

    rodando = True
    while rodando:
        exibir_menu_principal()

        opcao = input("Escolha uma opção acima: ").strip()

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            processar_conexao_api()
        elif opcao == "3":
            exibir_ranking()
        elif opcao == "0":
            print("\nValeu por usar o SoulUp! Cuide do planeta 🌎")
            rodando = False
        else:
            print("Opção inválida, tenta de novo.")


if __name__ == "__main__":
    main()