import random

#arcanos maiores
arc_maior = ["O Louco", "O Mago", "A Sacerdotisa", "A Imperatriz", "O Imperador",
             "O Hierofante", "Os Amantes", "O Carro", "A Força", "O Eremita",
             "A Roda da Fortuna", "A Justiça", "O Enforcado", "A Morte", "A Temperança",
             "O Diabo", "A Torre", "A Estrela", "A Lua", "O Sol", "O Julgamento", "O Mundo"
             ]

#naipes dos arcanos menores
naipes = ["Paus", "Copas", "Espadas", "Ouros"]
valores = ["Ás", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
figuras = ["Valete", "Dama", "Rainha", "Rei"]

#criando os arcanos menores
arc_menor = []

for naipe in naipes:
    for valor in valores:
        arc_menor.append(f"{valor} de {naipe}")
    for figura in figuras:
        arc_menor.append(f"{figura} de {naipe}")
        
#criando o baralho
baralho_tarot = arc_maior + arc_menor

#embaralha o baralho 
random.shuffle(baralho_tarot)

#sorteia cartas
cartas_sorteadas = random.sample(baralho_tarot, 5)
print(f"Cartas sortedas: {cartas_sorteadas}")