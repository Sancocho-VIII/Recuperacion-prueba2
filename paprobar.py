lista_usuario=[]
lista_ordenada=[]

num=0

num=int(input("Cuantos numeros desea ingresar? "))
for i in range(1,num+1):
    nums=int(input(f"Ingrese el numero {i}:"))
    lista_usuario.append(nums)
lista_dividida = lista_usuario[1:num]
print(lista_dividida)