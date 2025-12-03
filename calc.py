import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b

def power(a, b):
    return a ** b

def sqrt(a):
    if a < 0:
        raise ValueError("Raiz quadrada de número negativo não é permitida.")
    return math.sqrt(a)

__all__ = ["add", "subtract", "multiply", "divide", "power", "sqrt"]
