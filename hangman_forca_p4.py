import random
import string

WORDLIST_FILENAME = "words.txt"

def loadWords():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()
    print("  ", len(wordlist), "words loaded.")
    return wordlist


def chooseWord(wordlist):
    """
    wordlist (list): list of words (strings)

    Returns a word from wordlist at random
    """
    return random.choice(wordlist)


# Fim do Código auxiliar
# -----------------------------------

# Carrega a lista de palavras na variável wordlist
# para que possa ser acessado de qualquer lugar do programa

wordlist = loadWords()


def acertouAPalavra(palavraSecreta, palpite):
    '''
    palavraSecreta: string, palavra que o usuário tenta adivinhar
    palpite: list, letras que o usuário usosu até aqui
    returns: boolean, True se todas as letras de palavraSecreta estão em palpite;
    False caso contrário
    '''
    # ESCREVA SEU CÓDIGO AQUI...
    for letra in palavraSecreta:
        if letra not in palpite:
            return False
    return True


def getPalavraPalpite(palavraSecreta, palpite):
    '''
    palavraSecreta: string, palavra que o usuário tenta adivinhar
    palpite: list, letras que o usuário usou até aqui
    returns: string, composto por letras e sublinhados que representam 
	quais letras em (palavraSecreta foram adivinhadas até agora..
    '''
    # ESCREVA SEU CÓDIGO AQUI...
    resultado = ""
    for letra in palavraSecreta:
        if letra in palpite:
            resultado += letra
        else:
            resultado += "_ "
    return resultado
    


def getLetrasDisponiveis(palpite):
    '''
    palpite: lista, quais letras foram usadas até agora
    retorna: string, composta de letras que representam as letras que 
       ainda não foram usadas no palpite.
    '''
    # ESCREVA SEU CÓDIGO AQUI...
    letras = string.ascii_lowercase
    disponiveis = ""
    for letra in letras:
        if letra not in palpite:
            disponiveis += letra
    return disponiveis

    
def hangman(palavraSecreta):
    '''
     palavraSecreta: string, a palavra secreta a adivinhar.

     Inicia um jogo interativo de forca.

     * No início do jogo, informe ao usuário quantas
       letras que a palavraSecreta contém.

     * Peça ao usuário para fornecer um palpite (ou seja, letra) por rodada.

     * O usuário deve receber feedback imediatamente após cada palpite
       sobre se o palpite dele aparece na palavra do computador.

     * Após cada rodada, você também deve exibir para o usuário o
       palavra adivinhada até agora, bem como letras que o
       usuário ainda não adivinhou.

     Siga as outras limitações detalhadas na redação do problema.

    '''
    # ESCREVA SEU CÓDIGO AQUI...
    print("Bem-vindo ao Jogo da Forca!")
    print(f"Estou pensando em uma palavra de {len(palavraSecreta)} letras.")
    print("-------------")

    palpites = []
    tentativas = 8

    while tentativas > 0 and not acertouAPalavra(palavraSecreta, palpites):
        print(f"Você ainda tem {tentativas} tentativas.")
        print("Letras disponíveis:", getLetrasDisponiveis(palpites))
        print("Palavra atual:", getPalavraPalpite(palavraSecreta, palpites))  # <-- sempre mostra progresso
        palpite = input("Escolha uma letra: ").lower()

        if len(palpite) != 1 or palpite not in string.ascii_lowercase:
            print("Ops! Digite apenas UMA letra válida (a-z).")
        elif palpite in palpites:
            print("Ops! Você já tentou essa.")
        elif palpite in palavraSecreta:
            palpites.append(palpite)
            print("Boa escolha!")
        else:
            palpites.append(palpite)
            tentativas -= 1
            print("Ops! Essa você errou.")

        print("-------------")

    if acertouAPalavra(palavraSecreta, palpites):
        print("Parabéns, você ganhou! 🎉")
        print("A palavra era:", palavraSecreta)
    else:
        print(f"Sinto muito, você perdeu. A palavra era '{palavraSecreta}'.")

# Ao concluir a função hangan, remova as duas linhas de comentário abaixo
# e execute este arquivo para testar! (dica: você pode escolher sua própria
# palavra secreta enquanto estiver testando)

palavraSecreta = chooseWord(wordlist).lower()
hangman( palavraSecreta )