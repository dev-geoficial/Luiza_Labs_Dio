# usando a estrutura FOR
# basicamente ele pega um texto, e separa todas as vogais desse texto. 

texto = input("Digite um texto: ")

#CONSTANTE
VOGAIS = "aeiou"

# percorra na variável texto, e exiba as vogais, atribua as vogais na variável item.
for item in texto: 
    if item.lower() in VOGAIS:
        print(item)


