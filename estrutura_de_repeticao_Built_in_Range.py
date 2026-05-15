
# for com range, para a variável numero em um alcance de 1 a 11, exibe os numeros em sequência. 
# end finaliza a saída na horizontal. 
# range é uma função built-in do python ela é usada para produzir uma sequência de numeros inteiros
# a partir de um início (inclusivo) para fim (exclusivo)

for numero in range (1, 11):
    print(numero, end=" ")


# exibindo a tabuada do 5
# note que ele recebe três argumentos, start, step, e stop.


#                start, sstop, step
for numero in range (0, 51, 5):
    print (numero, end=" ")