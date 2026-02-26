import math # nos ayuda con las formulas como euler, logaritmo y cos

def biseccion(f, a, b, tol=1e-4, max_iter=20):# f es la función, a y b son los extremos del intervalo, tol es la tolerancia y max_iter es el número máximo de iteraciones
    print(f"{'Iter':<4} {'a':<15} {'b':<15} {'c':<15} {'f(a)':<15} {'f(b)':<15} {'f(c)':<15} {'Error':<15}")
    iteracion = 1
#operaciones correspondientes a cada iteración
    while iteracion <= max_iter:
        c = (a + b) / 2
        fa = f(a)
        fb = f(b)
        fc = f(c)
        error = (b - a) / 2

        print(f"{iteracion:<4} {a:<15.10f} {b:<15.10f} {c:<15.10f} {fa:<15.10f} {fb:<15.10f} {fc:<15.10f} {error:<15.10f}")
#iteraccion para verificar si el error es menor o igual a la tolerancia, si es así se imprime la raíz aproximada, el error final y el valor de f(c), y se termina la función. 
#termina la función. Si no, se verifica si f(a) y f(c) tienen signos opuestos, en ese caso se actualiza b a c, de lo contrario se actualiza a a c. Luego se incrementa el número de iteración.

        if error <= tol:
            print(f"\n Raíz aproximada: {c:.10f}")
            print(f"Error final: {error:.10f}")
            print(f"f(c) = {fc:.10f}\n")
            return
        if fa * fc < 0:
            b = c
        else:
            a = c
        iteracion += 1

    print(f"\n Se alcanzó el máximo de {max_iter} iteraciones.")
    print(f"Último c = {c:.10f}, f(c) = {fc:.10f}, error = {error:.10f}\n")

# Ejercicio 1
print("=" * 120)
print("Ejercicio 1: f(x) = x^3 - x - 2 en (1, 2)")
print("=" * 120)
biseccion(lambda x: x**3 - x - 2, 1, 2)

# Ejercicio 2
print("=" * 120)
print("Ejercicio 2: f(x) = cos(x) - x en (0, 1)")
print("=" * 120)
biseccion(lambda x: math.cos(x) - x, 0, 1)

# Ejercicio 3
print("=" * 120)
print("Ejercicio 3: f(x) = ln(x) + x en (0.1, 1)")
print("=" * 120)
biseccion(lambda x: math.log(x) + x, 0.1, 1)

# Ejercicio 4
print("=" * 120)
print("Ejercicio 4: f(x) = x^2 + 1 en (-1, 2)  ")
print("=" * 120)
biseccion(lambda x: x**2 + 1, -1, 2)

# Ejercicio 5
print("=" * 120)
print("Ejercicio 5: f(x) = e^x - 10 en (0, 1)  ")
print("=" * 120)
biseccion(lambda x: math.exp(x) - 10, 0, 1)