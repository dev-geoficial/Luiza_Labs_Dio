MAIOR_IDADE = 18

IDADE_ESPECIAL = 17

#if, elif e else

idade = int(input("Informe sua idade: "))

if idade >= MAIOR_IDADE:
    print("Você pode tirar sua habilitação!")
elif idade == IDADE_ESPECIAL:
     print("Pode fazer aulas práticas, mas não as teóricas!")
else:
     print ("vc não tem idade suficiente!")