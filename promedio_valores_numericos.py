# Programa: Cálculo del promedio de un conjunto de números

suma = 0
contador = 0

print("Ingrese los números uno por uno. Para terminar, ingrese 0.")

#Bucle
while True:
    numero = float(input("Ingrese un número: "))
    
    if numero == 0:
        break  # Finaliza la entrada de datos
    
    # Acumula la suma
    suma += numero   

    # Cuenta los números ingresados    
    contador += 1        

# Calcular el promedio
if contador == 0:
    print("No se ingresaron números.")
else:
    promedio = suma / contador
    print(f"Promedio de los números ingresados: {promedio:.2f}")
