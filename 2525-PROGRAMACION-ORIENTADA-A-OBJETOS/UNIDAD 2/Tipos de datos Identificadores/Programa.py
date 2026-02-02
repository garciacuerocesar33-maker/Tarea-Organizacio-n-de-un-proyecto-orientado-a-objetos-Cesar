# Este programa calcula el área de un rectángulo basado en el largo y ancho proporcionados por el usuario.
# Utiliza tipos de datos como float para las medidas, string para los mensajes, y boolean para validar entradas.

# Función para calcular el área de un rectángulo
def calcular_area_rectangulo(largo, ancho):
    # Multiplica el largo por el ancho para obtener el área
    area = largo * ancho
    return area


# Función principal del programa
def main():
    # Solicitar al usuario el largo del rectángulo (usando float para números decimales)
    largo_rectangulo = float(input("Ingresa el largo del rectángulo (en unidades): "))

    # Solicitar al usuario el ancho del rectángulo
    ancho_rectangulo = float(input("Ingresa el ancho del rectángulo (en unidades): "))

    # Validar que los valores sean positivos (usando boolean para la condición)
    valores_validos = largo_rectangulo > 0 and ancho_rectangulo > 0

    if valores_validos:
        # Calcular el área usando la función definida
        area_calculada = calcular_area_rectangulo(largo_rectangulo, ancho_rectangulo)

        # Mostrar el resultado (usando string para el mensaje)
        print(f"El área del rectángulo es: {area_calculada} unidades cuadradas.")
    else:
        # Mensaje de error si los valores no son válidos
        print("Error: Los valores deben ser números positivos.")


# Ejecutar la función principal
if __name__ == "__main__":
    main()