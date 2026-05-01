# 6. Lean Software Development
# ¿Qué es?: Una filosofía adaptada de la manufactura esbelta que busca optimizar recursos.
# ¿Para qué?: Para reducir costos y tiempos eliminando todo lo que no aporta valor al cliente final.
# ¿Cómo?: Aplicando 7 principios, entre ellos: eliminar desperdicios, 
# ampliar el aprendizaje, decidir lo más tarde posible y entregar lo más rápido posible.


# Idea: eliminar lo innecesario
# Versión con “desperdicio”:
def add_task(task, description=None, priority=None):
    print("Guardando en base de datos...")
    print("Enviando notificación...")
    return {"task": task}

# Versión Lean:
def add_task(task):
    return task