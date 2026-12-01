import os
import math

# Habilita los colores ANSI en la consola de Windows
os.system("")

# --- CODIGOS ANSI PARA COLORES ---
CYAN = '\033[36m'
VERDE = '\033[32m'
AMARILLO = '\033[33m'
ROJO = '\033[31m'
BLANCO = '\033[37m'
RESET = '\033[0m'

# --- FUNCIONES DE ALGEBRA LINEAL (OPERACIONES MATRICIALES) ---
def transponer_matriz(M):
    """Calcula la transpuesta M^T de una matriz de dimensiones m x n."""
    filas = len(M)
    columnas = len(M[0])
    return [[M[i][j] for i in range(filas)] for j in range(columnas)]

def multiplicar_matrices(A, B):
    """Multiplica dos matrices compatibles A (m x n) y B (n x p)."""
    filas_A = len(A)
    cols_A = len(A[0])
    cols_B = len(B[0])
    resultado = [[0.0 for _ in range(cols_B)] for _ in range(filas_A)]
    
    for i in range(filas_A):
        for j in range(cols_B):
            for k in range(cols_A):
                resultado[i][j] += A[i][k] * B[k][j]
    return resultado

def resolver_regresion_lineal(datos_x, datos_y):
    """
    Resuelve la ecuacion normal: (A^T * A) * x_hat = A^T * b
    Retorna intercepto (c), pendiente (m) y el coeficiente R^2.
    """
    n = len(datos_x)
    # Construir matriz de diseno A (n x 2) y vector columna b (n x 1)
    A = [[1.0, datos_x[i]] for i in range(n)]
    b = [[datos_y[i]] for i in range(n)]
    
    AT = transponer_matriz(A)
    ATA = multiplicar_matrices(AT, A)      # Matriz 2x2
    ATb = multiplicar_matrices(AT, b)      # Vector 2x1
    
    # Determinante de la matriz 2x2 (ATA)
    det = ATA[0][0] * ATA[1][1] - ATA[0][1] * ATA[1][0]
    if abs(det) < 1e-9:
        raise ValueError("La matriz A^T*A es singular (todos los valores de X son iguales).")
    
    # Inversa de ATA multiplicada por ATb: x_hat = (ATA)^-1 * ATb
    c = (ATA[1][1] * ATb[0][0] - ATA[0][1] * ATb[1][0]) / det
    m = (-ATA[1][0] * ATb[0][0] + ATA[0][0] * ATb[1][0]) / det
    
    # Calculo del coeficiente de determinacion R^2
    media_y = sum(datos_y) / n
    ss_tot = sum((y - media_y) ** 2 for y in datos_y)
    ss_res = sum((datos_y[i] - (m * datos_x[i] + c)) ** 2 for i in range(n))
    r2 = 1 - (ss_res / ss_tot) if ss_tot != 0 else 1.0
    
    return c, m, r2, ATA, ATb

# --- FUNCIONES DE VALIDACION Y VISUALIZACION ---
def pedir_flotante(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print(f"{ROJO}Error: Ingrese un valor positivo.{RESET}")
            else:
                return valor
        except ValueError:
            print(f"{ROJO}Error: Caracter invalido. Ingrese solo numeros.{RESET}")

def dibujar_grafica_ascii(datos_x, datos_y, c, m):
    """Dibuja una matriz de 12x25 en consola mostrando datos reales (*) y la recta (·)."""
    filas, cols = 12, 25
    lienzo = [[" " for _ in range(cols)] for _ in range(filas)]
    
    max_x = max(datos_x) * 1.2 if max(datos_x) > 0 else 10
    max_y = max(max(datos_y), m * max_x + c) * 1.15
    if max_y == 0:
        max_y = 10

    # Trazar la linea de regresion (·)
    for col in range(cols):
        x_val = (col / (cols - 1)) * max_x
        y_val = m * x_val + c
        fila = filas - 1 - int(round((y_val / max_y) * (filas - 1)))
        if 0 <= fila < filas:
            lienzo[fila][col] = f"{VERDE}·{RESET}"

    # Ubicar puntos historicos reales (*)
    for x_val, y_val in zip(datos_x, datos_y):
        col = int(round((x_val / max_x) * (cols - 1)))
        fila = filas - 1 - int(round((y_val / max_y) * (filas - 1)))
        if 0 <= fila < filas and 0 <= col < cols:
            lienzo[fila][col] = f"{ROJO}*{RESET}"

    print(f"\n{CYAN}--- GRAFICA DE TENDENCIA (Ventas vs Publicidad) ---{RESET}")
    print(f"Leyenda: {ROJO}*{RESET} Dato real historico   {VERDE}·{RESET} Recta de regresion")
    for f in range(filas):
        eje_y = f"{(max_y * (filas - 1 - f) / (filas - 1)):5.1f} |"
        print(eje_y + "".join(lienzo[f]))
    print("      +" + "-" * cols)
    print(f"       0{' ' * (cols - 6)}{max_x:5.1f} (Inversión X)")

# --- PROGRAMA PRINCIPAL ---
def main():
    print(f"{CYAN}{'='*55}")
    print("   SISTEMA DE PRONOSTICO DE VENTAS - REGRESION LINEAL")
    print(f"{'='*55}{RESET}")
    print("Seleccione el origen de los datos:")
    print("1. Usar datos del ejemplo analitico (4 meses)")
    print("2. Ingresar nuevos datos historicos manualmente")
    
    opcion = input("\nOpcion (1-2): ").strip()
    datos_x = []
    datos_y = []

    if opcion == "2":
        while True:
            try:
                n = int(input("¿Cuantos registros historicos desea ingresar? (minimo 2): "))
                if n >= 2:
                    break
                print(f"{ROJO}Debe ingresar al menos 2 puntos.{RESET}")
            except ValueError:
                print(f"{ROJO}Ingrese un numero entero valido.{RESET}")
        
        for i in range(n):
            print(f"\n--- Registro Mes {i+1} ---")
            x = pedir_flotante("Inversion en publicidad (en cientos de $): ")
            y = pedir_flotante("Ventas obtenidas (en miles de $): ")
            datos_x.append(x)
            datos_y.append(y)
    else:
        # Datos exactos del ejercicio manual
        datos_x = [1.0, 2.0, 3.0, 4.0]
        datos_y = [2.0, 3.0, 5.0, 6.0]
        print(f"\n{AMARILLO}Cargando datos base del problema analitico...{RESET}")

    try:
        c, m, r2, ATA, ATb = resolver_regresion_lineal(datos_x, datos_y)
        
        print(f"\n{CYAN}--- RESULTADOS DEL MODELO MATRICIAL ---{RESET}")
        print(f"Matriz A^T * A : [{ATA[0][0]:.2f}, {ATA[0][1]:.2f}] ; [{ATA[1][0]:.2f}, {ATA[1][1]:.2f}]")
        print(f"Vector A^T * b : [{ATb[0][0]:.2f}, {ATb[1][0]:.2f}]^T")
        print(f"{VERDE}Ecuacion obtenida: y = {m:.4f}x + {c:.4f}{RESET}")
        print(f"Bondad de ajuste (R^{2}): {r2*100:.2f}%")

        dibujar_grafica_ascii(datos_x, datos_y, c, m)

        # Modulo interactivo de prediccion
        while True:
            print(f"\n{AMARILLO}--- SIMULADOR DE PROYECCION ---{RESET}")
            inv_futura = pedir_flotante("Ingrese inversion futura a simular (0 para salir): ")
            if inv_futura == 0:
                break
            venta_estimada = m * inv_futura + c
            print(f"-> Para una inversion de {BLANCO}{inv_futura:.2f}{RESET} cientos de $, la venta proyectada es: {VERDE}{venta_estimada:.2f} mil ${RESET}")

    except ValueError as e:
        print(f"{ROJO}Error matemático: {e}{RESET}")
if __name__ == "__main__":
    main()