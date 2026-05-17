def carregar_palavras_dificeis():
    palavrasdificeis = []

    arquivo = open("palavrasdificeis.txt", "r")

    for linha in arquivo:
        partes = linha.strip().split(";")

        if len(partes) >= 3:
            palavra = partes[0]
            dica = partes[1]
            nivel = partes[2]

            palavrasdificeis.append([palavra, dica, nivel])

    arquivo.close()

    return palavrasdificeis