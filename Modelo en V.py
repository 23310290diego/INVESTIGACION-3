# 2. Modelo en V
# ¿Qué es?: Una extensión de la cascada que asocia cada fase de desarrollo con una fase específica de prueba.
# ¿Para qué?: Para garantizar la calidad y minimizar errores desde etapas tempranas.
# ¿Cómo?: Se visualiza como una "V". La parte descendente es la elaboración del software 
# y la ascendente es la ejecución de pruebas correspondientes a cada nivel de diseño.

# desarrollo
# Cada parte del desarrollo tiene su prueba.
def add(a, b):
    return a + b

# prueba asociada (unit testing)
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

test_add()
print("Pruebas pasadas")
#Cada módulo tiene validación
#Más robusto que cascada
#Muy usado en sistemas críticos