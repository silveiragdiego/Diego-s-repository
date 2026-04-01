import random

caracteres_permitidos =  "%+-/*!&$#?=@aæbcdefghijklnopqrstuvwxyzAÆBCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

tamanho = int(input("Digite o tamanho da senha"))

senha = ""

for i in range(tamanho):
    senha += random.choice(caracteres_permitidos)
    
    
print("Senha gerada: " + senha)