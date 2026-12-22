'''Exercício 9: Extração de Username para Log (Setor de Segurança) Para criar um log de
acessos, o sistema precisa extrair apenas a parte do nome do usuário de um e-mail
corporativo (tudo o que vem antes do @). Dado o e-mail
beatriz.oliveira@grupocorp.com, use a função .find() e o fatiamento de texto
para extrair e exibir apenas o nome beatriz.oliveira.'''

# Entrada de dados
email = "beatriz.oliveira@grupocorp.com"
posicao = email.find("@")
fatiamento = email[:posicao]

# Saida de dados
print(f"Username extraído: {fatiamento}")
