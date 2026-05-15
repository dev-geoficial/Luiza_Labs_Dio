conta_corrente = True
conta_salário = False

saldo = 100
saque = 2000
chque_especial = 1500

if conta_corrente:
    if saldo >= saque:
        print("saque realizado com sucesso! ")
    elif saque <= (saldo + chque_especial):
        print("saque realizado utilizando cheque especial!")
    else:
        print("Saldo insuficiente!")
else:
    print("conta não identificada!")
