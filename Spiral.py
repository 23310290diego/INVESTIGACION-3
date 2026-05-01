# 8. Spiral 
# ¿Qué?: Un modelo que combina el desarrollo iterativo con aspectos de la cascada, centrado en el análisis de riesgos.
# ¿Para qué?: Para proyectos de gran escala y alta criticidad donde un error puede ser muy costoso.
# ¿Cómo?: El proyecto se divide en ciclos de espiral. En cada vuelta se determinan objetivos, 
# se evalúan riesgos, se desarrolla/prueba y se planifica el siguiente ciclo.

# iterar evaluando riesgos
def develop(version):
    print(f"Desarrollando versión {version}")

def analyze_risk():
    print("Analizando riesgos...")

def evaluate():
    print("Evaluando con el cliente...")

# ciclo espiral
for i in range(1, 4):
    develop(i)
    analyze_risk()
    evaluate()


# Iterativo pero más estratégico
# Muy útil en proyectos grandes
# Reduce fallos costosos