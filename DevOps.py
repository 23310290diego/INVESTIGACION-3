# 7. DevOps
# ¿Qué es?: Una cultura y conjunto de prácticas que integran el desarrollo de software y las operaciones de sistemas.
# ¿Para qué?: Para que el ciclo de vida del desarrollo sea más corto y las entregas sean más confiables y frecuentes.
# ¿Cómo?: Mediante la automatización de pruebas y despliegues, 
# monitoreo constante y una comunicación estrecha entre los programadores y el equipo de IT.

# ejemplo simple de pipeline
# Automatización + integración continua
def build():
    print("Construyendo proyecto...")

def test():
    print("Ejecutando pruebas...")

def deploy():
    print("Desplegando aplicación...")

def pipeline():
    build()
    test()
    deploy()

pipeline()

# Automatiza todo
# Reduce errores humanos
# Clave en proyectos reales