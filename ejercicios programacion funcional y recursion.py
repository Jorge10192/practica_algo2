# -*- coding: utf-8 -*-
"""
Created on Tue May  5 11:05:22 2026

@author: Jorge
"""

# Problema A: Invertir lista

def invertir_recursivo(lista):
    if not lista: # Caso base
        return []
    return [lista[-1]] + invertir_recursivo(lista[:-1])

from functools import reduce

def invertir_funcional(lista):
    # El acumulador 'acc' empieza vacío, y por cada 'x' hacemos [x] + acc
    return reduce(lambda acc, x: [x] + acc, lista, [])

def invertir_imperativo(lista):
    resultado = []
    for i in range(len(lista) - 1, -1, -1):
        resultado.append(lista[i])
    return resultado

# Problema B: Permutaciones

def permutar_recursivo(lista):
    if len(lista) <= 1: return [lista]
    res = []
    for i in range(len(lista)):
        fijo = lista[i]
        resto = lista[:i] + lista[i+1:]
        for p in permutar_recursivo(resto):
            res.append([fijo] + p)
    return res


def permutar_funcional(lista):
    if not lista: return [[]]
    # Usamos reduce para construir las permutaciones insertando el 
    # primer elemento en todas las posiciones posibles de las permutaciones del resto.
    return reduce(lambda acc, x: [p[:i] + [x] + p[i:] 
                  for p in acc for i in range(len(p) + 1)], 
                  lista, [[]])


def permutar_imperativo(lista):
    res = [lista[:]]
    n = len(lista)
    c = [0] * n
    i = 0
    while i < n:
        if c[i] < i:
            if i % 2 == 0:
                lista[0], lista[i] = lista[i], lista[0]
            else:
                lista[c[i]], lista[i] = lista[i], lista[c[i]]
            res.append(lista[:])
            c[i] += 1
            i = 0
        else:
            c[i] = 0
            i += 1
    return res

#Problema C - Sumar elementos

# =============================================================================
# def sumar_recursivo(lista):
#     if not lista: return 0
#     return lista[0] + sumar_recursivo(lista[1:])
# =============================================================================

def sumar_funcional(lista):
    # Toma dos elementos, los suma, y el resultado lo suma con el siguiente
    return reduce(lambda x, y: x + y, lista, 0)

def sumar_imperativo(lista):
    total = 0
    for num in lista:
        total += num # Estado mutable: total cambia en cada iteración
    return total



# Manejo de metodos de funcionales (map, filter, reduce)

#############
#### map ####
#############

#Map pasar temperatura de un tipo a otro, requiere pasar todos los valores por
#una misma funcion cambio de temperatura.

celsius = [0, 10, 20, 30, 40]

# Fórmula: (C * 9/5) + 32
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))

print(fahrenheit) 
# Resultado: [32.0, 50.0, 68.0, 86.0, 104.0]

################
#### filter ####
################

puntajes = [45, 88, 59, 92, 100, 30, 75]

# La función lambda debe devolver True o False
aprobados = list(filter(lambda p: p >= 60, puntajes))

print(aprobados)
# Resultado: [88, 92, 100, 75]

# Combinacion de map y filter

precios = [50, 120, 80, 200, 300]

# 1. Filtramos los caros
# 2. Mapeamos el impuesto a esos filtrados
resultado = list(map(lambda p: p * 1.21, filter(lambda p: p > 100, precios)))

print(resultado)
# Resultado: [145.2, 242.0, 363.0]




# 3. Decorador anotacion

#import functools

def anota(funcion):
    #@functools.wraps(funcion) # Buena práctica para mantener metadatos de la original
    def envoltorio(*args, **kwargs):
        # 1. ACCIÓN PREVIA: Imprimir el rastro
        # Usamos args[0] si queremos ver el estado de la lista en esa llamada
        print(f"-> Entrando a: {funcion.__name__} | Argumentos: {args}")
        
        # 2. EJECUCIÓN: Llamamos a la función original
        resultado = funcion(*args, **kwargs)
        
        # 3. ACCIÓN POSTERIOR (Opcional): Ver qué devuelve cada nivel
        print(f"<- Saliendo de: {funcion.__name__} | Retornó: {resultado}")
        
        return resultado
    
    return envoltorio

# Aplicamos el decorador al caso recursivo de suma
@anota
def sumar_recursivo(lista):
    if not lista: # Caso base
        return 0
    # Caso recursivo
    return lista[0] + sumar_recursivo(lista[1:])

# Ejecución de prueba
print("INICIO DEL RASTREO:")
total = sumar_recursivo([1, 5, 10])
print(f"\nRESULTADO FINAL: {total}")
