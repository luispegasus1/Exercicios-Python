'''Exercício 2: Controle de Estoque de E-commerce (Logística)
Cenário: Um e-commerce começou o dia com 250 unidades de um smartphone no
estoque. Durante o dia, foram vendidos 78 unidades e chegaram mais 100 unidades de um
fornecedor. Objetivo: Atualize a variável de estoque e exiba o saldo final.'''

# Entrada de dados
estoque_inicial = 250
vendas = 78
reposicoes = 100
saldo_final = estoque_inicial - vendas + reposicoes

#Saida de dados
print(f"O saldo final do estoque é de {saldo_final} unidades.")
