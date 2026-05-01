# 1. Waterfall (Cascada)
# ¿Qué es ?: Un modelo lineal donde cada fase debe completarse antes de pasar a la siguiente.
# ¿Para qué?: Para proyectos con requisitos muy claros y fijos que no cambiarán durante el desarrollo.
# ¿Cómo?: Se sigue una secuencia rígida: Requisitos -> Análisis -> Diseño -> Codificación -> Pruebas -> Mantenimiento.


# sistema completo desde el inicio
# Idea: Todo se define antes → código final ya completo.
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "done": False})

    def complete_task(self, index):
        self.tasks[index]["done"] = True

    def list_tasks(self):
        for i, t in enumerate(self.tasks):
            status = "✔" if t["done"] else "✘"
            print(f"{i}: {t['task']} [{status}]")

# Uso final ya completo
tm = TaskManager()
tm.add_task("Aprender Python")
tm.add_task("Hacer proyecto")
tm.complete_task(0)
tm.list_tasks()
# Todo está definido desde el inicio
# No está preparado para cambios grandes
# Ideal si ya se sabe exactamente lo que se quiere