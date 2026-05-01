# 4. kanban
# ¿Qué?: Un método visual para gestionar el flujo de trabajo.
# ¿Para qué?: Para evitar la sobrecarga de trabajo y mejorar la eficiencia del equipo de forma continua.
# ¿Cómo?: Se utiliza un tablero con tarjetas y columnas. La regla principal es limitar el WIP
# no empezar tareas nuevas hasta terminar las que están en curso.
kanban = {
    "todo": ["Diseñar UI", "Crear backend"],
    "doing": [],
    "done": []
}

def move_task(task, source, target):
    kanban[source].remove(task)
    kanban[target].append(task)

# flujo continuo
move_task("Diseñar UI", "todo", "doing")
move_task("Diseñar UI", "doing", "done")

print(kanban)

# No hay iteraciones, todo fluye
# Ideal para mantenimiento o trabajo constante
# Visual y simple