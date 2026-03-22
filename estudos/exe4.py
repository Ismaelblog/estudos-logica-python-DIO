# Listas e Médias

# Programa que recebe uma lista de números e calcula a média

numeros = input("Digite uma lista de números separados por vírgula: ")
numeros_lista = [float(num.strip()) for num in numeros.split(",")]
media = sum(numeros_lista) / len(numeros_lista)
print(f"A média dos números é: {media}")