# while True:
#     notas = int(input("Digite a nota do aluno: "))
#     if notas >= 7:
#         print("Aprovado")
#     else:
#         print("Reprovado")
#     continuar = input("Deseja continuar? (s/n): ")
#     if continuar.lower() != "s":
#         break

# cont = 0
# palavra = input("Digite uma palavra: ")
# vogais = ['a', 'e', 'i', 'o', 'u']
# for letra in palavra:
#     if letra in vogais:
#         cont += 1
# print(f"A palavra '{palavra}' tem {cont} vogais.")

# num = int(input("Digite um número: "))
# if num % 2 == 0:
#     print(f"O número {num} é par.")
# else:
#     print(f"O número {num} é ímpar.")


# for i in range(5):
#     num = int(input("Digite um número: "))
#     maior = menor = num
#     if num > maior:
#         maior = num
#     if num < menor:
#         menor = num
# print(f"O maior número é {maior} e o menor é {menor}.")


lista = []
total = 0
while True:
    produto = int(input("Digite o valor do produto: "))
    if produto >= 100:
            lista.append(produto)       
    total += produto
    if produto == 0:
        break
print(f"A soma dos produtos é {total}.")
print(f"Produtos acima de 100: {lista}")