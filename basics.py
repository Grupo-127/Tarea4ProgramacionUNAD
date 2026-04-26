# ============================================================================
# Guía Completa para Aprender a Programar - Nivel Principiante
# ============================================================================
# Este archivo contiene ejemplos progresivos de los conceptos fundamentales.
# Ejecuta este archivo paso a paso y modifica los ejemplos para aprender.

# ============================================================================
# MÓDULO 1: CONCEPTOS BÁSICOS
# ============================================================================
print("=" * 60)
print("MÓDULO 1: CONCEPTOS BÁSICOS")
print("=" * 60)

# Un programa ejecuta instrucciones de arriba a abajo
print("Paso 1: Esto se ejecuta primero")
print("Paso 2: Esto se ejecuta segundo")
print("Paso 3: Esto se ejecuta tercero")

# Los comentarios comienzan con #
# Python ignora los comentarios

print("\n" + "=" * 60)
print("MÓDULO 2: VARIABLES Y TIPOS DE DATOS")
print("=" * 60)

# Enteros (int)
edad = 25
cantidad = -10
print(f"Edad: {edad}")
print(f"Cantidad: {cantidad}")

# Flotantes (float)
altura = 1.75
precio = 19.99
print(f"Altura: {altura}")
print(f"Precio: {precio}")

# Strings (str) - Texto
nombre = "Ana"
mensaje = "¡Hola a todos!"
print(f"Nombre: {nombre}")
print(f"Mensaje: {mensaje}")

# Booleanos (bool) - Verdadero o Falso
es_adulto = True
es_niño = False
print(f"¿Es adulto?: {es_adulto}")
print(f"¿Es niño?: {es_niño}")

# Listas (list)
frutas = ["manzana", "banana", "naranja"]
numeros = [1, 2, 3, 4, 5]
print(f"Primera fruta: {frutas[0]}")  # Acceso por índice
print(f"Números: {numeros}")

# Diccionarios (dict)
persona = {"nombre": "Carlos", "edad": 30, "ciudad": "Madrid"}
print(f"Nombre: {persona['nombre']}")
print(f"Edad: {persona['edad']}")

print("\n" + "=" * 60)
print("MÓDULO 3: OPERACIONES MATEMÁTICAS")
print("=" * 60)

# Suma
resultado = 10 + 5
print(f"10 + 5 = {resultado}")

# Resta
resultado = 10 - 5
print(f"10 - 5 = {resultado}")

# Multiplicación
resultado = 10 * 5
print(f"10 * 5 = {resultado}")

# División
resultado = 10 / 3
print(f"10 / 3 = {resultado}")

# División entera
resultado = 10 // 3
print(f"10 // 3 = {resultado}")

# Módulo (residuo)
resultado = 10 % 3
print(f"10 % 3 = {resultado}")

# Potencia
resultado = 2 ** 3
print(f"2 ** 3 = {resultado}")

print("\n" + "=" * 60)
print("MÓDULO 4: COMPARACIONES")
print("=" * 60)

print(f"10 > 5 es: {10 > 5}")      # True
print(f"10 < 5 es: {10 < 5}")      # False
print(f"10 == 10 es: {10 == 10}")  # True
print(f"10 != 5 es: {10 != 5}")    # True

print("\n" + "=" * 60)
print("MÓDULO 5: CONDICIONALES (IF-ELSE)")
print("=" * 60)

# IF simple
edad = 20
if edad >= 18:
    print("Eres mayor de edad")

# IF-ELSE
edad = 15
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")

# IF-ELIF-ELSE
calificacion = 85
if calificacion >= 90:
    print("Excelente!")
elif calificacion >= 80:
    print("Muy bien!")
elif calificacion >= 70:
    print("Bien")
else:
    print("Necesitas mejorar")

# Operadores lógicos
tiene_licencia = True
edad = 18
if edad >= 18 and tiene_licencia:
    print("Puedes conducir")

print("\n" + "=" * 60)
print("MÓDULO 6: BUCLES (LOOPS)")
print("=" * 60)

# BUCLE FOR - para cada elemento en una lista
print("Frutas disponibles:")
frutas = ["manzana", "banana", "naranja"]
for fruta in frutas:
    print(f"  - {fruta}")

# BUCLE FOR con range
print("Números del 0 al 4:")
for numero in range(5):
    print(f"  Número: {numero}")

# BUCLE WHILE
print("Contando de 0 a 4:")
contador = 0
while contador < 5:
    print(f"  Contador: {contador}")
    contador += 1  # Incrementar

# Salir de un bucle con BREAK
print("Parando en 5:")
for numero in range(10):
    if numero == 5:
        break
    print(f"  {numero}")

# Saltar con CONTINUE
print("Saltando el 3:")
for numero in range(5):
    if numero == 3:
        continue
    print(f"  {numero}")

print("\n" + "=" * 60)
print("MÓDULO 7: FUNCIONES")
print("=" * 60)

# Función simple sin parámetros
def saludar():
    print("¡Hola a todos!")

saludar()

# Función con parámetros
def saludar_persona(nombre):
    print(f"¡Hola, {nombre}!")

saludar_persona("Ana")
saludar_persona("Luis")

# Función que retorna un valor
def sumar(a, b):
    resultado = a + b
    return resultado

suma = sumar(5, 3)
print(f"5 + 3 = {suma}")

# Función con parámetros por defecto
def presentarse(nombre="Visitante", edad=0):
    print(f"Soy {nombre} y tengo {edad} años")

presentarse()  # Usa valores por defecto
presentarse("Carlos", 30)  # Usa valores propios

print("\n" + "=" * 60)
print("FIN DEL TUTORIAL BÁSICO")
print("=" * 60)
print("\n✅ Tutorial completado. Ahora:")
print("   1. Copia cada ejemplo a archivos separados")
print("   2. Modifica los valores y experimenta")
print("   3. Resuelve los ejercicios en la guía README_basics.md")
print("   4. ¡Practica todos los días!")