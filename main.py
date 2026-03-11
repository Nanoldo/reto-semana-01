import sys

def limpiar_valor(valor):
    """
    Limpia un valor individual:
    - Quita espacios
    - Elimina caracteres no validos
    - Retorna el numero limpio como string
    """
    valor_sin_espacios = valor.strip()
    caracteres_validos = '0123456789.-'
    resultado = ''
    for char in valor_sin_espacios:
        if char in caracteres_validos:
            resultado += char
    return resultado

def procesar_linea(linea):
    """
    Procesa una linea completa:
    - Separa por comas
    - Limpia cada valor
    - Trunca a entero
    - Suma todos
    - Retorna el resultado
    """
    valores = linea.split(',')
    suma = 0
    for valor in valores:
        valor_limpio = limpiar_valor(valor)
        if not linea:  # Si esta vacio
            return 0
        try:
            numero = int(float(valor_limpio))  # Primero a float, luego a int
        except ValueError:
            return 0  # Si no se puede convertir, es 0
        suma += numero
    return suma

def main():
    """
    Lee de stdin linea por linea
    Procesa cada linea
    Imprime el resultado
    """
    for linea in sys.stdin:
        suma_total = procesar_linea(linea)
        print(suma_total)

if __name__ == "__main__":
    main()