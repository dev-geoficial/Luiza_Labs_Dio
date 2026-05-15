#usa If ternário quando quer atender uma condição na mesma linha, usado pra mensagem mais simples. Ex.

#a variável saldo recebe o valor de 2000 e a variável saque recebe o valor de 1500

saldo = 2000
saque = 1500

# a variável status recebe a string "Sucesso" se o saldo for maior ou igual a variável saque se não ela recebe a astring "falha"
status =  "Suecesso" if saldo >= saque else "falha"

#imprime a mensagem com a variável em chaves utilizando f pra formatar a variável dentro das chaves. 
print(f"{status} ao realizar o saque" )

