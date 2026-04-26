# 🎓 MÓDULO 1: CONCEPTOS BÁSICOS DETALLADO

## Lección 1: ¿Qué es Programar?

### Definición Simple
**Programar** es dar **instrucciones ordenadas** a la computadora para que realice tareas específicas.

### Analogía del Mundo Real
Imagina que quieres explicarle a alguien cómo hacer un sándwich:

```
Instrucción 1: Toma dos rebanadas de pan
Instrucción 2: Coloca mantequilla en una rebanada
Instrucción 3: Agrega jamón y queso
Instrucción 4: Tapa con la otra rebanada
Instrucción 5: Corta por la mitad
```

⚠️ **Si saltas una instrucción o cambia el orden, el resultado puede ser diferente (o un desastre).**

La programación funciona así:
- La computadora sigue **cada instrucción en orden**
- Si falta algo, puede haber errores
- Un pequeño cambio puede cambiar el resultado

---

## Lección 2: ¿Qué es Python?

### Características de Python
- **Fácil de leer**: El código se parece al inglés
- **Versátil**: Sirve para casi todo (datos, web, automación, etc.)
- **Comunidad grande**: Hay mucha ayuda disponible
- **Gratis**: Es open source

### Ejemplo Comparativo
**JavaScript** (otro lenguaje):
```javascript
console.log("Hola");
```

**Python** (más legible):
```python
print("Hola")
```

Ves la diferencia? Python es más natural.

---

## Lección 3: Tu Primer Programa

### El Programa Más Simple del Mundo

```python
print("Hola, Mundo!")
```

Eso es. **Una sola línea**.

Cuando ejecutas esto:
1. Python lee la línea
2. Entiende que debe mostrar texto
3. Muestra en la pantalla: `Hola, Mundo!`

### Práctica:
📁 Crea un archivo: `01_hola_mundo.py`

Escriba:
```python
print("Hola, Mundo!")
```

Ejecuta en la terminal:
```
python 01_hola_mundo.py
```

**Resultado esperado:**
```
Hola, Mundo!
```

### Variaciones
Puedes imprimir lo que quieras:

```python
print("Mi nombre es Ana")
print("Nací en 2005")
print("Me encanta programar")
print()  # Línea en blanco
print("¡Hasta luego!")
```

**Resultado:**
```
Mi nombre es Ana
Nací en 2005
Me encanta programar

¡Hasta luego!
```

---

## Lección 4: La Indentación (Espacios)

### ¿Qué es Indentación?

**Indentación** = espacios al inicio de una línea.

En Python, la **indentación es muy importante**. Otros lenguajes no la necesitan, pero Python sí.

### Ejemplo:

```python
if 5 > 3:
    print("5 es mayor que 3")
    print("Esto también se imprime")

print("Esto siempre se imprime")
```

▶ Las líneas con espacios al inicio están "dentro" del `if`
▶ La última línea sin espacios está "fuera"

### Regla de Oro
- Usa **4 espacios** para cada nivel de indentación
- VS Code lo hace automáticamente (presiona Tab)
- **Jamás mezcles espacios con tabulaciones**

### ❌ Error Común
```python
if 5 > 3:
print("Esto causa error")  # ❌ NO tiene espacios
```

### ✅ Correcto
```python
if 5 > 3:
    print("Esto está bien")  # ✅ Tiene 4 espacios
```

---

## Lección 5: Comentarios

### ¿Qué son los Comentarios?

Los **comentarios** son notas que escribes en el código para explicar qué hace. **Python los ignora completamente**.

Se crean con `#`:

```python
# Esto es un comentario - Python no lo lee
print("Hola")  # Comentario al lado

# Los comentarios ocupan una línea completa
# Puedo escribir varias líneas
# Solo pongo # al inicio de cada una
```

### Para Qué Sirven

1. **Explicar tu código** (para ti o para otros)
2. **Dejar notas**
3. **Deshabilitar código temporalmente**

### Ejemplos

#### ❌ Mal: Comentario innecesario
```python
# Sumo 5 + 3
resultado = 5 + 3
```

Esto es obvio, no necesita explicación.

#### ✅ Bien: Comentario útil
```python
# Calculamos el total con impuesto del 21%
total = precio * 1.21
```

Aquí sí hay algo que no es obvio.

---

## Lección 6: Estructura Básica de un Programa

Un programa típico tiene esta estructura:

```python
# 1. COMENTARIO: Explicar qué hace el programa
# Este programa saluda al usuario

# 2. CÓDIGO: Las instrucciones
print("Bienvenido a mi programa")
print("Este es mi primer script")

# 3. COMENTARIO: Opcional, indicar el fin
# Fin del programa
```

**Orden importante:**
1. Comentario al inicio (opcional pero buena práctica)
2. El código
3. Comentarios explicativos donde sea necesario

---

## Lección 7: Ejecución Lineal

Python ejecuta el código **línea por línea, de arriba hacia abajo**.

### Ejemplo:

```python
print("Línea 1")
print("Línea 2")
print("Línea 3")
```

Se ejecuta así:
1. Primero: Línea 1
2. Segundo: Línea 2
3. Tercero: Línea 3

### Otro Ejemplo:

```python
edad = 25
print("Tu edad es:")
print(edad)
```

¿Qué pasa?
1. Se crea la variable `edad` con valor 25
2. Se imprime "Tu edad es:"
3. Se imprime el valor de edad (25)

**Resultado:**
```
Tu edad es:
25
```

---

## 🎯 Resumen del Módulo 1

| Concepto | Explicación |
|----------|-------------|
| **Programar** | Dar instrucciones ordenadas a la computadora |
| **Python** | Un lenguaje de programación fácil y versátil |
| **print()** | Función para mostrar texto en pantalla |
| **Indentación** | Espacios al inicio de líneas (4 espacios) |
| **Comentarios** | Notas explicativas con `#` que Python ignora |
| **Ejecución Lineal** | El código se ejecuta línea por línea, de arriba a abajo |

---

## 💪 Ejercicios Prácticos

### Ejercicio 1: Mi Introducción
Crea un archivo `ex01_introduccion.py` que imprima:
- Tu nombre
- Tu edad
- Por qué quieres aprender a programar
- Un mensaje de motivación

```python
# Ejemplo:
print("Mi nombre es Ana")
print("Tengo 20 años")
print("Quiero aprender a programar para crear aplicaciones")
print("¡Estoy motivada!")
```

### Ejercicio 2: Patrón de Números
Crea `ex02_patron.py` que imprima un patrón:

```python
print("1")
print("12")
print("123")
print("1234")
print("12345")
```

### Ejercicio 3: Arte en Consola
Crea `ex03_arte.py` que dibuje algo simple:

```python
print("   *")
print("  ***")
print(" *****")
print("*******")
```

---

## 🐛 Troubleshooting

### Error: "No such file or directory"
**Causa**: Guardaste el archivo con otro nombre o en otra carpeta

**Solución**: Verifica que:
1. El archivo esté guardado (Ctrl+S)
2. Estés en la carpeta correcta (`cd c:\Users\nacel\OneDrive\Desktop\web`)
3. El nombre sea exacto (`python 01_hola_mundo.py`)

### Error: "SyntaxError: invalid syntax"
**Causa**: Hay un error en el código (quizás falta algo)

**Solución**: 
- Verifica entre comillas: `print("texto")`
- Revisa paréntesis: están abiertos y cerrados
- Mira indentación: ¿tiene 4 espacios donde debería?

### La pantalla no muestra nada
**Causa**: El programa se ejecutó pero no pusiste `print()`

**Solución**: Agrega `print()` para ver resultados:
```python
print("Aquí voy!")
```

---

## ✅ Checklist: ¿Listo para Módulo 2?

- [ ] Entendí qué es programar
- [ ] Python está instalado en mi computadora
- [ ] Puedo crear archivos .py en VS Code
- [ ] Puedo ejecutar archivos desde la terminal
- [ ] Entendí qué hace print()
- [ ] Entiendo la indentación (4 espacios)
- [ ] Puedo escribir comentarios con #
- [ ] Resolví los 3 ejercicios

**Si contestaste SÍ a todo, ¡estás listo para el Módulo 2: Variables!**

---

## 📚 Recursos Extra

- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [Real Python - First Steps With Python](https://realpython.com/python-first-steps/)
- Prueba escribir código de más maneras (experimenta!)
