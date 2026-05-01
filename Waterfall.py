# 1. Waterfall (Cascada)
# ¿Qué?: Un modelo lineal donde cada fase debe completarse antes de pasar a la siguiente.
# ¿Para qué?: Para proyectos con requisitos muy claros y fijos que no cambiarán durante el desarrollo.
# ¿Cómo?: Se sigue una secuencia rígida: Requisitos -> Análisis -> Diseño -> Codificación -> Pruebas -> Mantenimiento.


# PROYECTO: Calculadora de Impuestos Fija
# Fase 1: Requisitos (No cambian: IVA es 16%)
# Fase 2: Diseño (Función simple)

def calcular_total(precio):
    # El código se escribe una sola vez al final del diseño
    iva = 0.16
    return precio * (1 + iva)

# Fase 3: Implementación
print(f"Total: {calcular_total(100)}")
# Si el cliente quiere cambiar el IVA, el proyecto debe reiniciarse legalmente.