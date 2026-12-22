'''Exercício 5: Conversão de Tempo de Contrato (Gestão de Projetos)
Cenário: Um contrato de manutenção de software tem a duração de 40 meses. O cliente
quer ver esse tempo no formato: "X anos e Y meses". Objetivo: Utilize os operadores de
divisão inteira e resto da divisão para converter os 40 meses.'''

# Entrada de dados

tempo = 40
anos = tempo // 12
meses = tempo % 12

# Saida de dados 
print(f"O contrato de manutenção tem duração de {anos} anos e {meses} meses.")
