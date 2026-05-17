def carregar_palavras_faceis():
    palavrasfacil = []

    arquivo = open("palavrasfaceis.txt", "r")

    for linha in arquivo:
        partes = linha.strip().split(";")

        if len(partes) >= 3:
            palavra = partes[0]
            dica = partes[1]
            nivel = partes[2]

            palavrasfacil.append([palavra, dica, nivel])

    arquivo.close()

    return palavrasfacil