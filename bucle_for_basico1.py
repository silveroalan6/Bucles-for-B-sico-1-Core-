# 1. Básico: números del 0 al 100
print("Ejercicio 1:")
for i in range(101):
    print(i)

# 2. Múltiplos de 2 entre 2 y 500
print("\nEjercicio 2:")
for i in range(2, 501, 2):
    print(i)

# 3. Contando Vanilla Ice
print("\nEjercicio 3:")
for i in range(1, 101):
    if i % 10 == 0:
        print("baby")
    elif i % 5 == 0:
        print("ice ice")
    else:
        print(i)

# 4. Suma de números pares hasta 500000
print("\nEjercicio 4:")
suma = 0
for i in range(0, 500001, 2):
    suma = suma + i
print("Suma total:", suma)

# 5. Regresame al 3
print("\nEjercicio 5:")
for i in range(2024, 0, -3):
    print(i)

# 6. Contador dinámico
print("\nEjercicio 6:")
numInicial = 3
numFinal = 10
multiplo = 2

for i in range(numInicial, numFinal + 1):
    if i % multiplo == 0:
        print(i)