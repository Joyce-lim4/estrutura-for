#Cadastro de usuários
#Crie uma lista com os nomes de usuários do sistema:
#usuarios = ["admin", “ana", "joana", "marcos"]
#Percorra a lista e mostre todos os logins cadastrados.

usuarios = ["admin", "Ana", "Joana", "Marcos"]

for usuario in usuarios:
    print("Cadastrado", usuario)

#2. Relatório de IDs de sessão
#Use um for com range() para gerar os IDs de sessão dos usuários de 1001 até 1004

for id in range(1001, 1005):
    print("Id:", id)

#3. Verificação de senha padrão
#Percorra a string "123456" e mostre cada caractere, simulando a verificação da senha padrão.

senha = "123456"

for caractere in senha:
    print(f"Verificando caractere: {caractere}")