# Programa para calcular el promedio de edad de 6 estudiantes
edades = []
for i in range(1, 7):
    while True:
        try:
            entrada = input(f"Ingrese la edad del estudiante {i}: ")
            edad = float(entrada)
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            edades.append(edad)
            break
        except ValueError:
            print("Por favor ingrese un número válido.")

promedio = sum(edades) / len(edades)
print(f"\nEl promedio de edad de los 6 estudiantes es: {promedio:.2f} años")
