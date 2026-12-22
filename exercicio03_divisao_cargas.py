'''Exercício 3: Divisão de Cargas (Logística/Transporte)
Cenário: Uma transportadora precisa levar 1.250 caixas em caminhões pequenos. Cada
caminhão suporta exatamente 12 caixas. Objetivo: 1. Quantos caminhões sairão
totalmente cheios? (Use //) 2. Quantas caixas sobrarão para serem enviadas em uma
última viagem menor? (Use %)'''

# Entrada de dados
caixas = 1250
capacidade_carga = 12
carga_completa = caixas // capacidade_carga
sobras = caixas % capacidade_carga

# Saida de dados
print(f"{carga_completa} caminhões sairão totalmente cheios.")
print(f"{sobras} caixas sobrarão para serem enviadas em uma última viagem menor.")
