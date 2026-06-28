# Desafío de Programación: El Sistema de Logística Intergaláctica
# Nivel: Introducción a la Programación (Listas, Diccionarios y Archivos)
# Versión: Lógica Pura (sin bloques try/except)

# 1. Definición de los mínimos de supervivencia requeridos en la estación
requisitos_minimos = {
    "Alimento": 100,
    "Oxígeno": 50,
    "Medicinas": 10,
    "Agua": 50
}

# 2. PROCESAMIENTO DEL INVENTARIO (Lectura de archivo y agrupación en diccionario)
inventario = {}

# Abrimos el archivo de datos en modo lectura
archivo = open("transmision.txt", "r")

for linea in archivo:
    # Limpiamos los saltos de línea extremos (\n)
    linea = linea.strip()
    
    # Separamos los datos por el punto y coma
    partes = linea.split(";")
    
    # Extraemos las variables correspondientes a cada columna
    categoria = partes[1]
    cantidad = int(partes[2]) # Convertimos a entero para poder sumar matemáticamente
    estado = partes[3]
    
    # Filtrado estratégico: Solo sumamos las cajas que están en buen estado
    if estado == "OK":
        # Si la categoría ya existe en nuestro diccionario, acumulamos el valor
        if categoria in inventario:
            inventario[categoria] = inventario[categoria] + cantidad
        # Si es la primera vez que encontramos esta categoría, la inicializamos
        else:
            inventario[categoria] = cantidad

# Cerramos el archivo de lectura
archivo.close()

print("=== INVENTARIO PROCESADO ===")
print(inventario)
print("============================\n")


# 3. EVALUACIÓN Y GENERACIÓN DEL REPORTE DE ALERTAS
print("--- Analizando niveles críticos ---")

# Abrimos el archivo de destino en modo escritura
archivo_alerta = open("alertas.txt", "w")

for categoria in inventario:
    cantidad_actual = inventario[categoria]
    cantidad_minima = requisitos_minimos[categoria]
    
    # Si la cantidad actual es menor al mínimo requerido, registramos la alerta
    if cantidad_actual < cantidad_minima:
        faltante = cantidad_minima - cantidad_actual
        mensaje = "ALERTA: " + categoria + " en estado crítico. Falta: " + str(faltante) + " unidades.\n"
        
        # Mostramos en pantalla para el operador de la estación
        print(mensaje.strip())
        
        # Escribimos de forma persistente en el archivo txt
        archivo_alerta.write(mensaje)

# Cerramos el archivo de escritura para guardar los cambios de forma segura
archivo_alerta.close()

print("\n[Proceso Completado] Archivo 'alertas.txt' generado con éxito.")
