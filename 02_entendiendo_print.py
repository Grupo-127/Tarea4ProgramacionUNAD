# ============================================================================
# ENTENDIENDO print("=" * 70) y print("\n" + "=" * 70)
# ============================================================================
# Explicación PASO A PASO con ejemplos visuales

print("=" * 80)
print("PARTE 1: ¿QUÉ ES EL ASTERISCO (*)?")
print("=" * 80)

# En Python, * tiene dos significados:
# 1. Multiplicación matemática: 5 * 3 = 15
# 2. REPETICIÓN DE TEXTO: cuando va con comillas

print("\n--- Ejemplo 1: Repetición simple ---")
print("*")           # Imprime UN asterisco
print("*" * 3)       # Imprime UN asterisco REPETIDO 3 veces
print("*" * 5)       # Imprime UN asterisco REPETIDO 5 veces
print("*" * 10)      # Imprime UN asterisco REPETIDO 10 veces

print("\n--- Ejemplo 2: Otros caracteres repetidos ---")
print("Repetir guiones: " + "-" * 15)
print("Repetir = : " + "=" * 15)
print("Repetir . : " + "." * 15)

print("\n" + "=" * 80)
print("PARTE 2: ¿QUÉ ES '=' * 70?")
print("=" * 80)

# "=" * 70 significa: Repetir el signo = 70 veces
print("\n--- Visualización ---")
print("Esto es = repetido 70 veces:")
print("=" * 70)

print("\n--- Comparación de diferentes números ---")
print("Repetir 10 veces:")
print("=" * 10)

print("\nRepetir 30 veces:")
print("=" * 30)

print("\nRepetir 50 veces:")
print("=" * 50)

print("\nRepetir 70 veces:")
print("=" * 70)

print("\n" + "=" * 80)
print("PARTE 3: ¿QUÉ ES \\n?")
print("=" * 80)

# \n es un "salto de línea" o "nueva línea"
# No se ve como un carácter, pero hace que el siguiente texto vaya a la siguiente línea

print("\n--- Sin \\n (todo en la misma línea) ---")
print("Línea 1 Línea 2 Línea 3")

print("\n--- Con \\n (en diferentes líneas) ---")
print("Línea 1\nLínea 2\nLínea 3")

print("\n--- Visualizando \\n con asteriscos ---")
print("*\n*\n*")

print("\n" + "=" * 80)
print("PARTE 4: COMBINANDO TODO - USANDO +")
print("=" * 80)

# El + une (concatena) dos textos
print("\n--- Uniendo textos con + ---")
print("Hola" + " " + "Mundo")           # Resultado: Hola Mundo
print("Python" + " " + "es" + " " + "genial")  # Resultado: Python es genial

print("\n--- Uniendo \\n con \"=\" * 20 ---")
texto = "\n" + "=" * 20
print("Esto es lo que guardamos en la variable:")
print(repr(texto))  # repr() muestra exactamente qué hay (incluyendo \n)

print("\n--- Ahora imprimamos el texto ---")
print(texto)

print("\n" + "=" * 80)
print("PARTE 5: ENTENDIENDO print(\"\\n\" + \"=\" * 70)")
print("=" * 80)

print("\n--- Paso a paso ---")
print("Paso 1: \\n es un salto de línea")
print("Paso 2: =\"* 70 es 70 signos de igual")
print("Paso 3: \\n + \"=\" * 70 une: UN SALTO DE LÍNEA + 70 IGUALES")
print("Paso 4: print() muestra el resultado:\n")

# Mostrar el resultado
print("\n" + "=" * 70)

print("\n--- Es lo mismo que esto (pero más compacto) ---")
print()
print("=" * 70)

print("\n" + "=" * 80)
print("PARTE 6: CASOS DE USO REALES")
print("=" * 80)

print("\n--- Separador visual para título ---")
print("=" * 60)
print("BIENVENIDO A MI PROGRAMA")
print("=" * 60)

print("\n--- Separador entre secciones ---")
print("\nSección 1: Información")
print("Aquí va la información...")
print("\n" + "-" * 40)

print("\nSección 2: Más información")
print("Aquí va más información...")

print("\n--- Creando un cuadro ---")
print("*" * 40)
print("*" + " " * 38 + "*")
print("*" + "   Mensaje importante   ".center(38) + "*")
print("*" + " " * 38 + "*")
print("*" * 40)

print("\n" + "=" * 80)
print("RESUMEN RÁPIDO")
print("=" * 80)

print("""
1. "TEXTO" * 5 = Repite TEXTO 5 veces
   Ejemplo: "-" * 10 produce ----------

2. \\n = Salto de línea (empieza en la siguiente línea)
   Ejemplo: "Hola\\nMundo" produce:
            Hola
            Mundo

3. "=" * 70 = Repite = 70 veces (línea horizontal)

4. "\\n" + "=" * 70 = Salto de línea + 70 iguales
   Resultado:
   (línea en blanco)
   ======================================================================

5. print("\\n" + "=" * 70) = Imprime todo lo anterior
""")

print("\n" + "=" * 80)
print("AHORA TÚ: PRUEBA ESTO")
print("=" * 80)

print("\n¿Cuál será el resultado de cada uno? Intenta adivinar:")

print("\n>>> print(\"*\" * 20)")
print("(Tu respuesta aquí) Resultado real:")
print("*" * 20)

print("\n>>> print(\"\\nHola\\nMundo\")")
print("(Tu respuesta aquí) Resultado real:")
print("\nHola\nMundo")

print("\n>>> print(\"+\" * 30)")
print("(Tu respuesta aquí) Resultado real:")
print("+" * 30)

print("\n✅ ¿Ves? No es complicado, solo tienes que recordar:")
print("   - * repite")
print("   - \\n hace saltos de línea")
print("   - + une textos")
