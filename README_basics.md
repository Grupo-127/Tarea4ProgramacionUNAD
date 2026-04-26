# 📚 Guía Completa para Aprender a Programar - Nivel Principiante

¡Bienvenido! Esta guía está diseñada para enseñarte **paso a paso** los fundamentos de la programación usando Python, desde cero. No necesitas experiencia previa.

---

## 📋 ÍNDICE DE CONTENIDOS

1. [Preparación Inicial](#preparación-inicial)
2. [Guía de Visual Studio Code](#guía-de-visual-studio-code)
3. [Módulo 1: Conceptos Básicos](#módulo-1-conceptos-básicos)
4. [Módulo 2: Variables y Tipos de Datos](#módulo-2-variables-y-tipos-de-datos)
5. [Módulo 3: Operaciones Matemáticas](#módulo-3-operaciones-matemáticas)
6. [Módulo 4: Entrada y Salida (Input/Output)](#módulo-4-entrada-y-salida)
7. [Módulo 5: Condicionales (if-else)](#módulo-5-condicionales)
8. [Módulo 6: Bucles (Loops)](#módulo-6-bucles)
9. [Módulo 7: Funciones](#módulo-7-funciones)
10. [Consejos y Buenas Prácticas](#consejos-y-buenas-prácticas)

---

## 🛠️ Preparación Inicial

### Requisito 1: Instalar Python

1. Ve a [python.org](https://www.python.org/downloads/)
2. Descarga **Python 3.x** (la última versión estable)
3. **Importante**: Al instalar, marca la opción **"Add Python to PATH"** (esto permite usar Python desde la terminal)
4. Verifica la instalación:
   - Abre una terminal (PowerShell en Windows)
   - Escribe: `python --version`
   - Deberías ver algo como: `Python 3.12.0`

### Requisito 2: Instalar Visual Studio Code

1. Ve a [code.visualstudio.com](https://code.visualstudio.com/)
2. Descarga e instala VS Code
3. Abre VS Code

---

## 🎓 Guía de Visual Studio Code

### Paso 1: Abrir tu Carpeta de Proyecto
1. En VS Code, ve a **File** > **Open Folder**
2. Selecciona: `C:\Users\nacel\OneDrive\Desktop\web`
3. Haz clic en "Select Folder"

### Paso 2: Instalar la Extensión de Python
1. En la barra lateral izquierda, busca el icono de **Extensions** (cuadrados)
2. Busca "Python"
3. Haz clic en la extensión **"Python"** de Microsoft e instálala
4. También instala **"Pylance"** para mejor soporte

### Paso 3: Crear tu Primer Archivo
1. En el Explorador (panel izquierdo), haz clic derecho en la carpeta
2. Selecciona **"New File"**
3. Nómbralo: `01_hola_mundo.py`
4. VS Code lo abrirá en el editor

### Paso 4: Escribir y Ejecutar Código
1. Escribe en el archivo:
   ```python
   print("¡Hola, Mundo!")
   ```
2. Presiona **Ctrl + S** para guardar
3. Abre la terminal integrada: **Ctrl + Shift + `** (o View > Terminal)
4. En la terminal, escribe: `python 01_hola_mundo.py`
5. ¡Presiona Enter y verás tu primer resultado!

### Atajos Útiles en VS Code
| Atajo | Función |
|-------|---------|
| `Ctrl + S` | Guardar |
| `Ctrl + Shift + `` | Abrir/cerrar terminal |
| `Ctrl + P` | Buscar archivos rápidamente |
| `Ctrl + F` | Buscar dentro del archivo |
| `Ctrl + H` | Buscar y reemplazar |
| `Ctrl + /` | Comentar/descomentar líneas |
| `Alt + Arriba/Abajo` | Mover línea |
| `Ctrl + D` | Duplicar línea |

---

## 📖 Módulo 1: Conceptos Básicos

### ¿Qué es Programar?
Programar es **dar instrucciones a la computadora** en un idioma que entienda. Python es uno de los lenguajes más fáciles para empezar.

### ¿Qué es un Programa?
Un programa es una **serie de instrucciones ordenadas** que ejecuta la computadora de arriba hacia abajo.

### Ejemplo:
```python
print("Paso 1")
print("Paso 2")
print("Paso 3")
```
Se ejecuta en orden: primero el paso 1, luego 2, luego 3.

### Comentarios
Los **comentarios** son notas en el código que Python ignora. Se usan con `#`:
```python
# Esto es un comentario
print("Esto se ejecuta")  # Este comentario está al final de la línea
```

---

## 📊 Módulo 2: Variables y Tipos de Datos

### ¿Qué es una Variable?
Una **variable** es un contenedor para almacenar información (como una caja etiquetada).

**Sintaxis:**
```python
nombre_variable = valor
```

### Tipos de Datos Principales

#### 1. **Enteros (int)** - Números sin decimales
```python
edad = 25
cantidad = -10
cero = 0
print(edad)  # Imprime: 25
```

#### 2. **Flotantes (float)** - Números con decimales
```python
altura = 1.75
precio = 19.99
print(altura)  # Imprime: 1.75
```

#### 3. **Strings (str)** - Texto
```python
nombre = "Ana"
mensaje = "¡Hola a todos!"
print(nombre)  # Imprime: Ana
```

#### 4. **Booleanos (bool)** - Verdadero o Falso
```python
es_adulto = True
es_niño = False
print(es_adulto)  # Imprime: True
```

#### 5. **Listas (list)** - Colecciones ordenadas
```python
frutas = ["manzana", "banana", "naranja"]
numeros = [1, 2, 3, 4, 5]
mixto = [1, "texto", 3.14, True]
print(frutas[0])  # Imprime: manzana (primer elemento)
```

#### 6. **Diccionarios (dict)** - Pares clave-valor
```python
persona = {"nombre": "Carlos", "edad": 30}
print(persona["nombre"])  # Imprime: Carlos
```

### Práctica
Crea un archivo `02_variables.py` y experimenta con cada tipo de dato.

---

## 🧮 Módulo 3: Operaciones Matemáticas

### Operadores Básicos
```python
# Suma
resultado = 10 + 5  # 15

# Resta
resultado = 10 - 5  # 5

# Multiplicación
resultado = 10 * 5  # 50

# División (resultado decimal)
resultado = 10 / 3  # 3.333...

# División entera (sin decimales)
resultado = 10 // 3  # 3

# Módulo (residuo)
resultado = 10 % 3  # 1

# Potencia
resultado = 2 ** 3  # 8

print(resultado)
```

### Operadores de Comparación
```python
10 > 5      # True (10 es mayor que 5)
10 < 5      # False
10 == 5     # False (no son iguales)
10 != 5     # True (son diferentes)
10 >= 10    # True
10 <= 5     # False
```

---

## ⌨️ Módulo 4: Entrada y Salida

### Salida: `print()`
```python
print("Hola")
print(25)
print("Tengo", 25, "años")

# Múltiples líneas
print("""
Línea 1
Línea 2
Línea 3
""")
```

### Entrada: `input()`
```python
# Capturar información del usuario
nombre = input("¿Cuál es tu nombre? ")
print("Hola,", nombre)

# input() siempre devuelve texto, necesitas convertir para números
edad = input("¿Cuál es tu edad? ")
edad = int(edad)  # Convertir a número
print("Tienes", edad, "años")

# Más ejemplos de conversión
numero_texto = "42"
numero = int(numero_texto)  # Convertir a entero

decimal_texto = "3.14"
decimal = float(decimal_texto)  # Convertir a flotante
```

---

## 🔀 Módulo 5: Condicionales

### `if` - Si (condición verdadera)
```python
edad = 20

if edad >= 18:
    print("Eres mayor de edad")
    print("Puedes votar")
```

### `if-else` - Si o Si No
```python
edad = 15

if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")
```

### `if-elif-else` - Múltiples condiciones
```python
calificacion = 85

if calificacion >= 90:
    print("Excelente")
elif calificacion >= 80:
    print("Muy bien")
elif calificacion >= 70:
    print("Bien")
else:
    print("Necesitas mejorar")
```

### Operadores Lógicos
```python
# AND - Ambas deben ser verdaderas
if edad >= 18 and tiene_licencia:
    print("Puedes conducir")

# OR - Una de las dos
if es_fin_de_semana or es_feriado:
    print("No hay clases")

# NOT - Negar
if not es_lunes:
    print("No es lunes")
```

---

## 🔄 Módulo 6: Bucles

### Bucle `for` - Para cada elemento
```python
# Iterar sobre una lista
frutas = ["manzana", "banana", "naranja"]

for fruta in frutas:
    print(fruta)

# Iterar números
for numero in range(5):  # 0, 1, 2, 3, 4
    print(numero)

# Iterar con rango
for numero in range(1, 6):  # 1, 2, 3, 4, 5
    print(numero)
```

### Bucle `while` - Mientras se cumpla condición
```python
contador = 0

while contador < 5:
    print(contador)
    contador += 1  # Incrementar

# Salida: 0, 1, 2, 3, 4
```

### Control de Bucles
```python
# break - Salir del bucle
for numero in range(10):
    if numero == 5:
        break
    print(numero)
# Imprime: 0, 1, 2, 3, 4

# continue - Saltar la iteración actual
for numero in range(5):
    if numero == 2:
        continue
    print(numero)
# Imprime: 0, 1, 3, 4
```

---

## 🔧 Módulo 7: Funciones

### ¿Qué es una Función?
Una **función** es un bloque de código reutilizable que realiza una tarea específica.

### Definir una Función
```python
def saludar():
    print("¡Hola!")

# Llamar (usar) la función
saludar()
```

### Funciones con Parámetros
```python
def saludar(nombre):
    print(f"¡Hola, {nombre}!")

saludar("Ana")  # Imprime: ¡Hola, Ana!
saludar("Luis")  # Imprime: ¡Hola, Luis!
```

### Funciones con Retorno
```python
def sumar(a, b):
    resultado = a + b
    return resultado

suma = sumar(5, 3)
print(suma)  # Imprime: 8
```

### Parámetros por Defecto
```python
def presentarse(nombre="Visitante", edad=0):
    print(f"Soy {nombre} y tengo {edad} años")

presentarse()  # Usa valores por defecto
presentarse("Carlos", 30)  # Usa valores personalizados
```

---

## ✅ Consejos y Buenas Prácticas

### 1. **Indentación**
Python usa espacios para saber qué código pertenece a cada bloque:
```python
if edad >= 18:
    print("Esto dentro del if")  # 4 espacios
    print("También aquí")
print("Esto fuera")
```

### 2. **Nombres de Variables**
```python
# ✅ Buenos
nombre_usuario = "Ana"
edad_actual = 25
es_mayor_edad = True

# ❌ Evitar
n = "Ana"  # Muy vago
NombreUsuario = "Ana"  # Usar snake_case
nombreusuario = "Ana"  # Difícil de leer
```

### 3. **Comentarios Útiles**
```python
# ✅ Comenta el "por qué", no el "qué"
# Convertor la edad de cadena a entero porque input() devuelve texto
edad = int(input("Tu edad: "))

# ❌ Comentarios innecesarios
edad = int(edad)  # Convertir edad a entero
```

### 4. **Mensajes Claros**
```python
# Mejor
print(f"Hola, {nombre}. Tienes {edad} años.")

# Menos claro
print(nombre, edad)
```

### 5. **Prueba tu Código**
- Ejecuta tu código frecuentemente
- Prueba con diferentes valores
- No tengas miedo de cometer errores; los errores te enseñan

---

## 📚 Estructura de Aprendizaje Recomendada

1. **Semana 1**: Módulos 1-3 (Básicos, Variables, Operaciones)
2. **Semana 2**: Módulos 4-5 (Entrada/Salida, Condicionales)
3. **Semana 3**: Módulos 6-7 (Bucles, Funciones)
4. **Semana 4+**: Proyectos pequeños combinando todo

---

## 🎯 Ejercicios de Práctica

Crea archivos con los siguientes ejercicios:

### Ejercicio 1: Información Personal
Pide al usuario su nombre y edad, y imprime un mensaje personalizado.

### Ejercicio 2: Números Pares
Imprime todos los números pares del 1 al 20.

### Ejercicio 3: Multiplicación
Crea una función que multiplique dos números.

### Ejercicio 4: Mayor de Tres
Crea una función que reciba tres números y devuelva el mayor.

### Ejercicio 5: Contador
Crea un bucle que pida al usuario números hasta que escriba "salir".

---

## 🆘 Troubleshooting

| Problema | Solución |
|----------|----------|
| "command not found: python" | Reinstala Python y marca "Add to PATH" |
| "SyntaxError: invalid syntax" | Revisa la indentación y paréntesis |
| "NameError: name 'x' is not defined" | Asegúrate de haber creado la variable antes |
| "TypeError: can only concatenate str (not "int") to str" | Convierte tipos: `str(edad)` |
| El código no se ejecuta | ¿Guardaste el archivo? Presiona `Ctrl + S` |

---

## 📖 Recursos Adicionales

- [Python Official Documentation](https://docs.python.org/3/)
- [W3Schools Python Tutorial](https://www.w3schools.com/python/)
- [Real Python Tutorials](https://realpython.com/)
- [Codecademy Python Course](https://www.codecademy.com/learn/learn-python-3)

---

**¡Recuerda**: La programación se aprende **practicando**. Experimenta, comete errores y aprende de ellos. ¡Adelante!