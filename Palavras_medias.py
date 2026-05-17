def carregar_palavras_medias():
    palavrasmedias = []

    arquivo = open("palavrasmedias.txt", "r")

    for linha in arquivo:
        partes = linha.strip().split(";")

        if len(partes) >= 3:
            palavra = partes[0]
            dica = partes[1]
            nivel = partes[2]

            palavrasmedias.append([palavra, dica, nivel])

    arquivo.close()

    return palavrasmedias