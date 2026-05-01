# 5. XP (Extreme Programming)
# ¿Qué es?: Una metodología centrada en las mejores prácticas de ingeniería de software.
# ¿Para qué?: Para elevar la calidad del código y la capacidad de respuesta ante nuevas necesidades del cliente.
# ¿Cómo?: Implementando prácticas como Pair Programming (dos personas programando en una computadora), 
# pruebas unitarias constantes y lanzamientos muy frecuentes.

# TDD: primero prueba
# Primero escribes la prueba que falla y luego el código.
def test_multiply():
    assert multiply(2, 3) == 6

# implementación
def multiply(a, b):
    return a * b

test_multiply()