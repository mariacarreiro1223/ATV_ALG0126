import random
from Palavras_faceis import carregar_palavras_faceis
from Palavras_medias import carregar_palavras_medias
from Palavras_dificeis import carregar_palavras_dificeis
from datetime import datetime 

                                                   
max_errof = 6
max_errom = 5
max_errod = 7

print("============================")
print("\n     PALAVRA SECRETA")
print("\n============================")
user = input("\nDigite seu nome de usuário: ")

print("\nMuito prazer " ,user,", este é um jogo de adivinhar palavras")

menu = -1

while (menu != "4"):
    print("===========================================================")
    menu = input("\nMenu:\n1 - Iniciar\n2 - Regras do jogo\n3 - Trocar de usuário\n4 - Sair\n")

    if (menu == "1"):
        lvl = -1
        while(lvl != "4"):
         lvl = input("\nQual nível deseja jogar?\n1 - Fácil\n2 - Médio\n3 - Difícil\n4 - Voltar\n")

         match lvl:
             case "1":
                 erros = []
                 pont = 0
                 tentativas = 0

                 if (lvl == "1"):
                     facil = carregar_palavras_faceis()
                     sor_facil = random.choice(facil)

                     palavra_secretaf = sor_facil[0]
                     dicaf = sor_facil[1]
                     nivelf = sor_facil[2]

                     letrasf = ["_"]*len(palavra_secretaf)

                     print(" ".join(letrasf))
                     print("Dica: ",dicaf)
                     while True:
                         letra = input("\nDigite uma letra: ").lower()

                         if len(letra) != 1:
                             print("Digite UMA letra!")
                             continue
                        
                         if letra in letrasf or letra in erros:
                             print("Você já tentou essa letra")
                             continue

                         if letra in palavra_secretaf:
                             pont = pont + 10
                             print("Boa! A letra ", letra," está na palavra.")
                             tentativas = tentativas + 1
                             for i, char in enumerate(palavra_secretaf):
                                 if char == letra:
                                     letrasf[i] = letra
                                    
                    
                         else:
                             pont = pont - 5
                             print("A letra ",letra," não está na palavra :(")
                             tentativas = tentativas + 1
                             erros.append(letra)

                         print("Palavra:", " ".join(letrasf))
                         print("Erros:", ", ".join(erros))
                         print("Tentativas restantes: ", max_errof - len(erros))

                         if (pont < 0):
                             pont = 0

                         if "_" not in letrasf:
                             print("Parabéns, você ganhou, a palavra era: ", palavra_secretaf)
                             print("Sua pontuação foi de: ",pont," pontos")
                             registros = open("registros.txt","a")
                             data = datetime.now() 
                             datatexto = data.strftime("%d/%m/%Y %H:%M") 
                             texto = (
                                 datatexto + ";" + 
                                 user + ";" + str(pont) + " pontos ;" + 
                                 str(tentativas) + " tentativas" + ";" +
                                 palavra_secretaf + "\n"
                             )
                             registros.write(texto)
                             registros.close()
                             lvl = "4"
                             break

                         if (len(erros)>= max_errof):
                             print("GAME OVER\nA palavra era: ",palavra_secretaf)
                             print("Sua pontuação foi de: ",pont," pontos")
                             registros = open("registros.txt","a")
                             data = datetime.now() 
                             datatexto = data.strftime("%d/%m/%Y %H:%M") 
                             texto = (
                                 datatexto + ";" + 
                                 user + ";" + str(pont) + " pontos ;" + 
                                 str(tentativas) + " tentativas" + ";" +
                                 palavra_secretaf + "\n"
                             )
                             registros.write(texto)
                             registros.close()                             
                             lvl = "4"
                             break

                         

             case "2":
                 erros = []
                 pont = 0
                 tentativas = 0
                 if (lvl == "2"):
                     media = carregar_palavras_medias()
                     sor_media = random.choice(media)

                     palavra_secretam = sor_media[0]
                     dicam = sor_media[1]
                     nivelm = sor_media[2]

                     letrasm = ["_"]*len(palavra_secretam)

                     print(" ".join(letrasm))
                     print("Dica: ",dicam)
                     while True:
                         letra = input("\nDigite uma letra: ").lower()

                         if len(letra) != 1:
                             print("Digite UMA letra!")
                             continue
                        
                         if letra in letrasm or letra in erros:
                             print("Você já tentou essa letra")
                             continue

                         if letra in palavra_secretam:
                             pont = pont + 10
                             print("Boa! A letra ", letra," está na palavra.")
                             tentativas = tentativas + 1
                             for i, char in enumerate(palavra_secretam):
                                 if char == letra:
                                     letrasm[i] = letra
                    
                         else:
                             pont = pont - 5
                             print("A letra ",letra," não está na palavra :(")
                             tentativas = tentativas + 1
                             erros.append(letra)

                         print("Palavra:", " ".join(letrasm))
                         print("Erros:", ", ".join(erros))
                         print("Tentativas restantes: ", max_errom - len(erros))

                         if (pont < 0):
                             pont = 0

                         if "_" not in letrasm:
                             print("Parabéns, você ganhou, a palavra era: ", palavra_secretam)
                             print("Sua pontuação foi de: ",pont," pontos")
                             registros = open("registros.txt","a")
                             data = datetime.now() 
                             datatexto = data.strftime("%d/%m/%Y %H:%M") 
                             texto = (
                                 datatexto + ";" + 
                                 user + ";" + str(pont) + " pontos ;" + 
                                 str(tentativas) + " tentativas" + ";" +
                                 palavra_secretam + "\n"
                             )
                             registros.write(texto)
                             registros.close()  
                             lvl = "4"                           
                             break
                             
                             

                         if (len(erros)>= max_errom):
                             print("GAME OVER\nA palavra era: ",palavra_secretam)
                             print("Sua pontuação foi de: ",pont," pontos")
                             registros = open("registros.txt","a")
                             data = datetime.now() 
                             datatexto = data.strftime("%d/%m/%Y %H:%M") 
                             texto = (
                                 datatexto + ";" + 
                                 user + ";" + str(pont) + " pontos ;" + 
                                 str(tentativas) + " tentativas" + ";" +
                                 palavra_secretam + "\n"
                             )
                             registros.write(texto)
                             registros.close()
                             lvl = "4"
                             break              
             case "3":
                 erros = []
                 pont = 0
                 tentativas = 0
                 if (lvl == "3"):
                     dificil = carregar_palavras_dificeis()
                     sor_dificil = random.choice(dificil)

                     palavra_secretad = sor_dificil[0]
                     dicad = sor_dificil[1]
                     niveld = sor_dificil[2]

                     letrasd = ["_"]*len(palavra_secretad)

                     print(" ".join(letrasd))
                     print("Dica: ",dicad)
                     while True:
                         letra = input("\nDigite uma letra: ").lower()

                         if len(letra) != 1:
                             print("Digite UMA letra!")
                             continue
                        
                         if letra in letrasd or letra in erros:
                             print("Você já tentou essa letra")
                             continue

                         if letra in palavra_secretad:
                             pont = pont + 10
                             print("Boa! A letra ", letra," está na palavra.")
                             tentativas = tentativas + 1
                             for i, char in enumerate(palavra_secretad):
                                 if char == letra:
                                     letrasd[i] = letra
                    
                         else:
                             pont = pont - 5
                             print("A letra ",letra," não está na palavra :(")
                             tentativas = tentativas + 1
                             erros.append(letra)

                         print("Palavra:", " ".join(letrasd))
                         print("Erros:", ", ".join(erros))
                         print("Tentativas restantes: ", max_errod - len(erros))

                         if (pont < 0):
                             pont = 0

                         if "_" not in letrasd:
                             print("Parabéns, você ganhou, a palavra era: ", palavra_secretad)
                             print("Sua pontuação foi de: ",pont," pontos")
                             registros = open("registros.txt","a")
                             data = datetime.now() 
                             datatexto = data.strftime("%d/%m/%Y %H:%M") 
                             texto = (
                                 datatexto + ";" + 
                                 user + ";" + str(pont) + " pontos ;" + 
                                 str(tentativas) + " tentativas" + ";" +
                                 palavra_secretad + "\n"
                             )
                             registros.write(texto)
                             registros.close()
                             lvl = "4"
                             break

                         if (len(erros)>= max_errod):
                             print("GAME OVER\nA palavra era: ",palavra_secretad)
                             print("Sua pontuação foi de: ",pont," pontos")
                             registros = open("registros.txt","a")
                             data = datetime.now() 
                             datatexto = data.strftime("%d/%m/%Y %H:%M") 
                             texto = (
                                 datatexto + ";" + 
                                 user + ";" + str(pont) + " pontos;" + 
                                 str(tentativas) + " tentativas" + ";" +
                                 palavra_secretad + "\n"
                             )
                             registros.write(texto)
                             registros.close()
                             lvl = "4"
                             break
                         
    if(menu == "2"):
        arquivo = open("regras.txt","r",encoding="utf-8")
        regras = arquivo.read()
        print(regras)
        arquivo.close()
        
    if(menu == "3"):
        user = input("Digite seu nome de usuário: ")

    if (menu == "4"):
     print("Até mais...")
    

