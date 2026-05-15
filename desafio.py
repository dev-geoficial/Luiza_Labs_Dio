#todo numero divisível por 2 é par!!! 
# num % 2 == 0

num = int(input("Digite um numero: "))

resto = (num-1) % 2 == 0 
resto_2 = (num+1) % 2 != 0 

print(resto)

print(f"o numero que vc escolheu é {num}")
print(f"O antecessor é {num-1} ")
print(f"O sucessor é {num+1} ")
print(f"O antecessor é par? {resto}")
print(f"o sucessor é impar? {resto_2}")

# revisão

''' 
num = int(input("Digite um numero: "))

suc = num+1
print(f"O sucessor é: {suc}")

ant = num-1 
print(f"O antecessor é: {ant}")

'''