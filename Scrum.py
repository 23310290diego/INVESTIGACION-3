# 3. Scrum
# ¿Qué es?: Un marco ágil basado en iteraciones cortas llamadas sprints.
# ¿Para qué sirve?: Para proyectos donde los requisitos cambian constantemente y se necesita adaptabilidad.

# ¿Cómo funciona?:Se divide el trabajo en sprints (1–4 semanas)

# El código se organiza en incrementos, en el Sprint 1 solo haces el Login, en el Sprint 2 el Dashboard
# SPRINT 1: Autenticación 
class User:
    def login(self, creds):
        return "Acceso concedido"

# SPRINT 2: Funcionalidad de Reportes
# Se añade valor sobre lo que ya funcionaba
class UserReport(User):
    def get_data(self):
        return {"ventas": 5000}