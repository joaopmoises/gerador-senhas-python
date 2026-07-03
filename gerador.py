import random

print("=== Gerador de Senhas ===")

tamanho = int(input("Tamanho da senha: "))

caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%&*"

senha = ""

for i in range(tamanho):
    senha += random.choice(caracteres)

print("Senha Gerada:", senha)

