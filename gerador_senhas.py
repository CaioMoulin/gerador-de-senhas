"""
Gerador de Senhas Seguras
=========================
Programa de terminal que cria senhas aleatórias e avalia a força delas.

Como rodar:
    python gerador_senhas.py

Ideia principal: usamos o módulo "secrets" (e NÃO o "random") porque ele foi
feito para segurança. O "random" é previsível demais para senhas.
"""

import math      # para calcular logaritmo (força da senha)
import secrets   # sorteio seguro, próprio para senhas
import string    # já traz prontas as listas de letras e números

# ---------------------------------------------------------------------
# 1) OS CONJUNTOS DE CARACTERES
# ---------------------------------------------------------------------
# string.ascii_lowercase = "abcdefghijklmnopqrstuvwxyz" (e assim por diante)
MINUSCULAS = string.ascii_lowercase
MAIUSCULAS = string.ascii_uppercase
NUMEROS = string.digits
SIMBOLOS = "!@#$%&*?-_+="

# Caracteres que se parecem e confundem quando lemos: o zero e a letra O, etc.
PARECIDOS = "0Oo1lI"

# Lista pequena de palavras para a opção "frase-senha" (várias palavras juntas).
PALAVRAS = [
    "gato", "lua", "pedra", "rio", "nuvem", "cafe", "livro", "vento", "ponte", "fogo",
    "mapa", "trem", "barco", "sol", "chave", "folha", "mar", "torre", "ovo", "bola",
    "pipa", "nave", "verde", "azul", "tigre", "ilha", "trigo", "mel", "dado", "neve",
    "campo", "radio", "pixel", "robo", "cacto", "lago", "vela", "trilha", "fruta", "porta",
    "banco", "carta", "cinto", "dente", "escada", "faca", "gelo", "hotel", "igreja", "jarra",
    "kiwi", "lapis", "mesa", "ninho", "oculos", "prato", "queijo", "rosa", "sapo", "tinta",
    "urso", "vidro", "xadrez", "zebra", "areia", "bolso", "cesta", "disco", "espada", "flauta",
    "garfo", "horta", "ima", "jogo", "lampada", "moeda", "nota", "ouro", "pente", "quadro",
    "relogio", "sino", "tenda", "uva", "vaso", "arco", "bruma", "cobre", "duna", "eixo",
    "fada", "grama", "heroi", "isca", "joia", "lenha", "musgo", "navio", "oasis", "pluma",
    "raio", "selva", "tomate", "unha", "vale", "arvore", "bambu", "coral", "delta", "estrela",
    "farol", "gaita", "helice", "inverno", "jaca", "koala", "limao", "manga", "nabo", "onda",
    "pinha", "rocha", "sorvete", "tubo", "vulcao", "abelha", "brisa", "cometa", "dragao", "escudo",
]


# ---------------------------------------------------------------------
# 2) GERAR SENHA NORMAL
# ---------------------------------------------------------------------
def gerar_senha(tamanho, usar_maiusculas=True, usar_numeros=True,
                usar_simbolos=True, evitar_parecidos=False):
    """Cria uma senha aleatória e devolve como texto."""

    # Começamos só com minúsculas e vamos juntando os grupos escolhidos.
    grupos = [MINUSCULAS]
    if usar_maiusculas:
        grupos.append(MAIUSCULAS)
    if usar_numeros:
        grupos.append(NUMEROS)
    if usar_simbolos:
        grupos.append(SIMBOLOS)

    # Se a pessoa quer evitar caracteres parecidos, tiramos eles de cada grupo.
    if evitar_parecidos:
        novos_grupos = []
        for grupo in grupos:
            sem_parecidos = ""
            for letra in grupo:
                if letra not in PARECIDOS:
                    sem_parecidos = sem_parecidos + letra
            novos_grupos.append(sem_parecidos)
        grupos = novos_grupos

    # A senha precisa de pelo menos 1 caractere de cada grupo.
    if tamanho < len(grupos):
        raise ValueError("O tamanho precisa ser pelo menos " + str(len(grupos)) + ".")

    # Junta todos os grupos em um "saco" único de onde vamos sortear.
    todos = "".join(grupos)

    # Passo A: sorteia 1 caractere de cada grupo (garante a variedade).
    caracteres = []
    for grupo in grupos:
        caracteres.append(secrets.choice(grupo))

    # Passo B: completa o resto com sorteios do saco inteiro.
    while len(caracteres) < tamanho:
        caracteres.append(secrets.choice(todos))

    # Passo C: embaralha, senão os primeiros caracteres seriam sempre
    # "uma minúscula, uma maiúscula, um número...".
    # O secrets não tem embaralhar pronto, então fazemos nós mesmos
    # (método de Fisher-Yates, trocando cada posição com uma sorteada).
    for i in range(len(caracteres) - 1, 0, -1):
        j = secrets.randbelow(i + 1)  # número sorteado de 0 até i
        caracteres[i], caracteres[j] = caracteres[j], caracteres[i]

    return "".join(caracteres)


# ---------------------------------------------------------------------
# 3) GERAR FRASE-SENHA (várias palavras)
# ---------------------------------------------------------------------
def gerar_frase(quantidade_palavras, separador="-"):
    """Cria algo como 'lua-trem-cafe-pixel-4821'. Fácil de lembrar e digitar."""
    escolhidas = []
    for _ in range(quantidade_palavras):
        escolhidas.append(secrets.choice(PALAVRAS))
    numero = secrets.randbelow(9000) + 1000   # número de 1000 a 9999
    return separador.join(escolhidas) + separador + str(numero)


def entropia_da_frase(quantidade_palavras):
    """
    Para frases, a conta é outra: cada palavra foi sorteada de uma lista de
    N palavras, então vale log2(N) bits. O número final (1000 a 9999) são 9000
    possibilidades. Contar letra por letra daria um valor MUITO exagerado,
    porque quem ataca sabe que a frase é feita de palavras.
    """
    return quantidade_palavras * math.log2(len(PALAVRAS)) + math.log2(9000)


# ---------------------------------------------------------------------
# 4) AVALIAR A FORÇA
# ---------------------------------------------------------------------
def calcular_entropia(senha):
    """
    Entropia = quantos "bits" de aleatoriedade a senha tem.
    Fórmula: tamanho x log2(tamanho do alfabeto usado).
    Quanto maior, mais difícil de adivinhar.
    """
    alfabeto = 0
    # Olhamos que tipos de caractere aparecem na senha.
    if any(c in MINUSCULAS for c in senha):
        alfabeto += len(MINUSCULAS)
    if any(c in MAIUSCULAS for c in senha):
        alfabeto += len(MAIUSCULAS)
    if any(c in NUMEROS for c in senha):
        alfabeto += len(NUMEROS)
    if any(c not in MINUSCULAS + MAIUSCULAS + NUMEROS for c in senha):
        alfabeto += len(SIMBOLOS)
    if alfabeto == 0:
        return 0.0
    return len(senha) * math.log2(alfabeto)


def classificar_forca(entropia):
    """Transforma o número de bits em uma nota fácil de entender."""
    if entropia < 40:
        return "Fraca"
    if entropia < 60:
        return "Média"
    if entropia < 80:
        return "Forte"
    return "Muito forte"


# ---------------------------------------------------------------------
# 5) PARTE INTERATIVA (conversa com o usuário)
# ---------------------------------------------------------------------
def perguntar_sim_nao(pergunta, padrao=True):
    """Pergunta s/n. Se a pessoa só apertar Enter, usa o valor padrão."""
    dica = "[S/n]" if padrao else "[s/N]"
    resposta = input(pergunta + " " + dica + " ").strip().lower()
    if resposta == "":
        return padrao
    return resposta in ("s", "sim", "y", "yes")


def perguntar_numero(pergunta, padrao, minimo, maximo):
    """Pergunta um número inteiro e repete até a pessoa digitar algo válido."""
    while True:
        resposta = input(pergunta + " [" + str(padrao) + "] ").strip()
        if resposta == "":
            return padrao
        if resposta.isdigit() and minimo <= int(resposta) <= maximo:
            return int(resposta)
        print("  Digite um número inteiro entre " + str(minimo) + " e " + str(maximo) + ".")


def mostrar_resultado(senha, entropia=None):
    """Mostra a senha e a avaliação de força (entropia já calculada é opcional)."""
    if entropia is None:
        entropia = calcular_entropia(senha)
    print()
    print("  Sua senha:  " + senha)
    print("  Força:      " + classificar_forca(entropia) + " (" + str(round(entropia)) + " bits)")
    print()


def menu():
    """Loop principal: mostra opções até a pessoa escolher sair."""
    print("=" * 40)
    print("   GERADOR DE SENHAS SEGURAS")
    print("=" * 40)

    while True:
        print("1) Senha aleatória")
        print("2) Frase-senha (palavras)")
        print("3) Avaliar uma senha que eu já tenho")
        print("0) Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            tamanho = perguntar_numero("Tamanho da senha?", 16, 4, 128)
            maiusculas = perguntar_sim_nao("Usar letras maiúsculas?")
            numeros = perguntar_sim_nao("Usar números?")
            simbolos = perguntar_sim_nao("Usar símbolos?")
            parecidos = perguntar_sim_nao("Evitar caracteres parecidos (0/O, 1/l)?", padrao=False)
            senha = gerar_senha(tamanho, maiusculas, numeros, simbolos, parecidos)
            mostrar_resultado(senha)
        elif opcao == "2":
            quantidade = perguntar_numero("Quantas palavras?", 6, 2, 12)
            mostrar_resultado(gerar_frase(quantidade), entropia_da_frase(quantidade))
        elif opcao == "3":
            senha = input("Digite a senha para avaliar: ")
            if senha == "":
                print("  Nada digitado.\n")
            else:
                mostrar_resultado(senha)
        elif opcao == "0":
            print("Até a próxima!")
            break
        else:
            print("  Opção inválida.\n")


# Este "if" faz o menu rodar só quando executamos este arquivo diretamente
# (e não quando outro arquivo, como o de testes, importa as funções daqui).
if __name__ == "__main__":
    menu()
