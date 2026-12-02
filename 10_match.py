x = float(input("informe o valor de x: ").replace(',','.'))
y = float(input("informe o valor de y: ").replace(',','.'))

# menu 
print("1 -soma")
print("2 - subtraçao")
print("3 - multiplicaçao")
print("4 - divisao")
opcao = input("opçao desejada: ").strip()

match opcao:
    case "1":
        print (f"A soma dos numeros e: {x+y}")
    case "2":
                print (f"A subtrçao dos numeros e:{x-y}")
    case "3":
        print(f"A multiplicacao dos numeros e: {x*y}")
    case "4":
        print(f"A multiplicacao dos numeros e: {x/y}")
    case _:
        print("opcao invalida")
    
        




