# Importa a biblioteca random para escolher palavras de forma aleatória
import random

# Dicionário com lista de palavras
dados = {
    "palavras": ['python', 'programa', 'fiap', 'computador', 'terminal']
}

# Matriz para o bonequinho da forca (lista de lista) desenho em forma de lista de strings
forca = [
 
    ],
    [
        " -----",
        " |   |",
        " O   |",
        "     |",
        "     |",
        "     |",
        "========="
    ],
    [
        " -----",
        " |   |",
        " O   |",
        " |   |",
        "     |",
        "     |",
        "========="
    ],
    [
        " -----",
        "  |   |",
        "  O   |",
        " /|   |",
        "      |",
        "      |",
        "========="
    ],
    [
        " -----",
        "  |   |",
        "  O   |",
        " /|\\ |",
        "      |",
        "      |",
        "========="
    ],
    [
        " -----",
        "  |   |",
        "  O   |",
        " /|\\ |",
        " /    |",
        "      |",
        "========="
    ],
    [
        " -----",
        "  |   |",
        "  O   |",
        " /|\\ |",
        " / \\ |",
        "      |",
        "========="
    ]
]


# Define a função escolher_palavra() 
def escolher_palavra():
    #Escolhe uma palavra do dicionário aleatoriamente
    return random.choice(dados["palavras"])

# Define a função que exibe o estado atual do jogo no terminal
def exibir_jogo(palavra, letras_certas, letras_erradas, erros):
    # Desenha o bonequinho conforme o número de erros
    for linha in forca[erros]:
        print(linha)
    # Exibe a palavra secreta, substituindo as letras não descobertas por _
    print('Palavra:', ' '.join([letra if letra in letras_certas else '_' for letra in palavra]))
    # Exibe as letras erradas já tentadas 
    print('Letras erradas:', ' '.join(letras_erradas))
    # Exibe a quantidade de erros
    print(f'Erros: {erros}/6\n')

# Função para cada jogador jogar a sua vez
def jogar_partida(nickname):
    palavra = escolher_palavra() #guarda a palavra sorteada
    letras_certas = [] #lista de letras já acertadas
    letras_erradas = [] #lista de letras erradas
    erros = 0 #contador de erros 
 
    # Frase para informar a vez do jogador
    print(f"\n Vez do jogador: {nickname}\n")

    # O jogo roda em loop até o jogador acertar todas as letras ou errar 6x 
    while erros < 6 and set(letras_certas) != set(palavra):
        # Exibe o estado atual do jogo
        exibir_jogo(palavra, letras_certas, letras_erradas, erros)
        # Pede para o jogador digitar uma letra
        tentativa = input('Digite uma letra: ').lower() #lower para transformar a letra em minuscula

        # Validação de entrada / só 1 letra por vez e sem numeros ou caracter especial
        while not tentativa.isalpha() or len(tentativa) != 1:
            print("Entrada inválida! Digite apenas UMA letra do alfabeto.")
            tentativa = input('Digite uma letra: ').lower() #lower para transformar a letra em minuscula

        # Se a letra está na palavra e ainda não foi usada, adiciona em letras_certas           
        if tentativa in palavra and tentativa not in letras_certas:
            letras_certas.append(tentativa)
        # Se a letra não está na palavra e ainda não foi usada, adiciona em letras_erradas e soma +1 em erros
        elif tentativa not in palavra and tentativa not in letras_erradas:
            letras_erradas.append(tentativa)
            erros += 1
         # Caso a letra já tenha sido tentada antes, avisa o jogador
        else:
            print('Letra já usada!')

    # Após sair do loop, exibe o estado final do jogo
    exibir_jogo(palavra, letras_certas, letras_erradas, erros)

    #Se todas as letras foram acertadas vitória
    if set(letras_certas) == set(palavra):
        print(f' {nickname} acertou a palavra!')
    #Caso contrário derrota, mostrando a palavra correta.
    else:
        print(f' {nickname} perdeu! A palavra era: {palavra}')

    return erros  # retorna o número de erros para comparar depois

# Função principal para todar o jogo com 2 jogadores
def jogar():
    # Pede o nome dos jogadores 
    jogador1 = input("Digite o seu nome de usuario Jogador 1: ")
    jogador2 = input("Digite o seu nome de usuario Jogador 2: ")

    # Cada jogador joga sua vez
    erros_j1 = jogar_partida(jogador1)
    erros_j2 = jogar_partida(jogador2)

    # Compara os resultados 
    print("\n RESULTADO FINAL ")
    print(f"{jogador1} terminou com {erros_j1} erros.")
    print(f"{jogador2} terminou com {erros_j2} erros.")

    if erros_j1 < erros_j2:
        print(f" {jogador1} venceu com menos erros!")
    elif erros_j2 < erros_j1:
        print(f" {jogador2} venceu com menos erros!")
    else:
        print("Empate! Ambos cometeram o mesmo número de erros!")

jogar()