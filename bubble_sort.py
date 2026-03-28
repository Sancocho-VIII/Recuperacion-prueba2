lista_usuario=[]
lista_ordenada=[]
num=0
n=0
num=int(input("Cuantos numeros desea ingresar? "))
for i in range(1,num+1):
    nums=int(input(f"Ingrese el numero {i}:"))
    lista_usuario.append(nums)
    lista_ordenada.append(nums)
for j in range(num-1):
    for k in range(num-1-j):
        if lista_ordenada[k]>lista_ordenada[k+1]:
            n=lista_ordenada[k]
            lista_ordenada[k]= lista_ordenada[k+1]
            lista_ordenada[k+1]=n

print(f"La lista original es: {lista_usuario}")
print(f"La lista ordenada es: {lista_ordenada}")


        

    
