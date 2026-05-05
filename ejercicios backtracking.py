# -*- coding: utf-8 -*-
"""
Created on Tue May  5 02:50:43 2026

@author: Jorge
"""


#####################
#### BACKTRAKING ####
#####################

# 1. Permutaciones

def permutaciones(lista: list[int]) -> list[list[int]]:
    resultados = []

    def backtrack(camino_actual, opciones_restantes):
        # Caso Base: Si no quedan números, tenemos una permutación completa
        if not opciones_restantes:
            resultados.append(camino_actual)
            return

        for i in range(len(opciones_restantes)):
            # 1. Elegimos un número
            numero_elegido = opciones_restantes[i]
            
            # 2. Creamos nuevas opciones quitando el elegido
            nuevas_opciones = opciones_restantes[:i] + opciones_restantes[i+1:]
            
            # 3. Exploramos (recursión)
            backtrack(camino_actual + [numero_elegido], nuevas_opciones)
            
            # Al volver de la recursión, el bucle 'for' simplemente 
            # pasa al siguiente número, haciendo el "backtrack" automáticamente.

    backtrack([], lista)
    return resultados

# =============================================================================
# print(permutaciones([1, 2, 3]))
# 
# =============================================================================

# Datos iniciales
laberinto = [
    [0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0]
]
INICIO = (0, 0)
FIN = (3, 4)

def es_valida(pos, laberinto, camino_actual):
    f, c = pos
    filas = len(laberinto)
    columnas = len(laberinto[0])
    # 1. ¿Está dentro de la matriz? 2. ¿Es pasillo (0)? 3. ¿No lo pisé ya?
    return (0 <= f < filas and 0 <= c < columnas and 
            laberinto[f][c] == 0 and 
            pos not in camino_actual)

def avanzar(pos, direccion):
    f, c = pos
    movimientos = {'N': (f-1, c), 'S': (f+1, c), 'E': (f, c+1), 'O': (f, c-1)}
    return movimientos.get(direccion, pos)

# --- CASO A: BUSCAR SOLO LA PRIMERA ---
def buscar_una_solucion(laberinto, inicio, fin):
    def backtrack(camino):
        actual = camino[-1]
        if actual == fin:
            return camino # Éxito: devolvemos el camino
        
        for d in ['S', 'E', 'N', 'O']:
            proxima = avanzar(actual, d)
            if es_valida(proxima, laberinto, camino):
                res = backtrack(camino + [proxima])
                if res is not None: # Propagación: si alguien encontró algo, cortamos
                    return res
        return None
    return backtrack([inicio])

# --- CASO B: BUSCAR TODAS ---
def buscar_todas_las_soluciones(laberinto, inicio, fin):
    todas = [] # Bolsa recolectora
    def backtrack(camino):
        actual = camino[-1]
        if actual == fin:
            todas.append(list(camino)) # Guardamos copia y NO retornamos valor
            return # Volvemos para que el 'for' siga probando otras ramas
        
        for d in ['S', 'E', 'N', 'O']:
            proxima = avanzar(actual, d)
            if es_valida(proxima, laberinto, camino):
                backtrack(camino + [proxima]) # Llamada simple, el motor sigue
    
    backtrack([inicio])
    return todas

# =============================================================================
# # --- EJECUCIÓN ---
# print("--- Una solución ---")
# print(buscar_una_solucion(laberinto, INICIO, FIN))
# 
# print("\n--- Todas las soluciones ---")
# caminos = buscar_todas_las_soluciones(laberinto, INICIO, FIN)
# for i, c in enumerate(caminos):
#     print(f"Camino {i+1}: {c}")
# =============================================================================
    



# 3. SODOKU 5x5, 0 representa que la posicion no fue ocupada.

# Ejemplo de Tablero 5x5 (0 es vacío)
tablero_inicial = [
    [1, 0, 0, 0, 0],
    [0, 0, 2, 0, 0],
    [0, 0, 0, 4, 0],
    [0, 0, 0, 0, 5],
    [0, 3, 0, 0, 0]
]

import copy

def solucionar_sudoku(tablero_inicial, buscar_todas=False):
    N = len(tablero_inicial)
    tablero = copy.deepcopy(tablero_inicial)
    resultados = []

    # --- Funciones de Soporte (Esenciales) ---
    def es_valido(f, c, num):
        for i in range(N):
            if tablero[f][i] == num or tablero[i][c] == num:
                return False
        return True

    def encontrar_vacia():
        for f in range(N):
            for c in range(N):
                if tablero[f][c] == 0: return f, c
        return None

    # --- Corazón del Backtracking ---
    def backtrack():
        celda = encontrar_vacia()
        
        # 1. CASO BASE
        if not celda:
            if buscar_todas:
                resultados.append(copy.deepcopy(tablero))
                return False # "Mentimos" para que el motor siga buscando
            else:
                return True # Éxito real para cortar la recursión

        fila, col = celda

        # 2. BUCLE DE OPCIONES
        for num in range(1, N + 1):
            # 3. PODA (Validación previa)
            if es_valido(fila, col, num):
                # 4. MARCAR (Hacer el movimiento)
                tablero[fila][col] = num
                
                # 5. RECURSIÓN
                if backtrack() and not buscar_todas:
                    return True # Propagación del éxito (solo si buscamos una)
                
                # 6. DESHACER (Backtrack / Limpiar estado)
                tablero[fila][col] = 0
        
        return False

    backtrack()
    return resultados if buscar_todas else (tablero if encontrar_vacia() is None else "Sin solución")