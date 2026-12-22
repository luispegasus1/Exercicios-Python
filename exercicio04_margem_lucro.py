'''Exercício 4: Análise de Margem de Lucro (Financeiro)
Cenário: Uma consultoria faturou R$ 15.000,00 em um projeto. Os custos fixos foram de R$
5.000,00 e o imposto sobre o faturamento é de 15%. Objetivo: Calcule o imposto, o lucro
líquido e a margem de lucro (Lucro / Faturamento). No final, crie uma variável booleana
chamada meta_atingida que verifica se a margem de lucro é superior a 0.30 (30%).'''

# Entrada de dados
faturamento = 15000
custo_fixo = 5000
imposto = 0.15

valor_imposto = faturamento * imposto
lucro_liquido = faturamento - valor_imposto - custo_fixo
margem_lucro = lucro_liquido / faturamento
meta_atingida = margem_lucro > 0.30

# Saida de dados
print(f"Valor do imposto: R${valor_imposto:.2f}.")
print(f"Lucro líquido: R${lucro_liquido:.2f}.")
print(f"Margem de lucro: {margem_lucro:.2%}.")
print(f"A margem de lucro é superior a 30%? {meta_atingida}.")
