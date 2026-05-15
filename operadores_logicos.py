# AND = tudo precisa ser True
# OR =  apenas um precisa ser True

print(True and True)
print(True or False)
print(True and False)
print(True or True)
print(False and False)
print(False or False)

# MAIOR (>)  E MENOR (<)

saldo = 1000
saque = 250
limite = 200
conta_especial = True

exp = saldo >= saque and saque <= limite or conta_especial and saldo >= saque
print(exp)

exp_2 = (saldo >= saque and saque <=limite) or (conta_especial and saldo >= saque)
print(exp_2)

# saldo maior ou igual ao saque e saque menor ou igual ao limite
conta_normal_com_saldo_suficiente = saldo >= saque and saque <= limite

# conta especial e saldo menor que saque menor ou igual ao saque
conta_especial_com_saldo_suficiente = conta_especial and saldo >= saque

exp_3 = conta_normal_com_saldo_suficiente or conta_especial_com_saldo_suficiente
print(exp_3)

