 # TODO: Crie um programa que receba do usuario o nome, a massa e 
# a altuta, e calcule  seu ICM (indice de massa corporal).
# apos modtrar o IMC; O PROGRAMA DEVE INFORMAR  DE ACORDO COM O 
# valor do seu IMC:
# - IMC < 18.5 "usuario esta  abaixo do peso"
# - IMC < 25: "usuario esta no peso ideal"
# - IMC < 30: "usuario esta acima do peso"
# - IMC < 35: "usuario esta obeso"
# - IMC < 40: " usuario esta com obesidade nivel 2"
# - se nao tiver nenhum dos casos acima :
# "usuario esta com obesidade morbida"
# NOTE : icm = massa /(altura***2)

nome = input("informe seu nome: ") 
massa = float(input("informe sua massa (kg): ")) 
altura = float(input("informe sua altura (m): ")) 

icm = massa / (altura ** 2)

print(f"Seu IMC é: {icm:.2f}")

if icm < 18.5:
    print("usuario esta  abaixo do peso")
elif icm < 25:
    print("usuario esta no peso ideal")
elif icm < 30:
    print("usuario esta acima do peso")
elif icm < 35:
    print("usuario esta obeso")
elif icm < 40:
    print(" usuario esta com obesidade nivel 2")
else:
    print("usuario esta com obesidade morbida")