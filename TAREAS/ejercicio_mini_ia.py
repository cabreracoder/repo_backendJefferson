#Vas a crear una pequeña "IA" que evalúa si una persona puede entrar a un laboratorio secreto.
#Debe usar: Funciones (def), Parámetros, return, Condicionales, Valores por defecto, Keyword arguments
#Reglas del sistema
#La "IA" evaluará:
#Nivel de Python (0–100)
#Nivel de Matemáticas (0–100)
#Experiencia en IA (True/False)

#CREO LA FUNCION PARA CALCULAR EL NIVEL PROMEDIO DE PYTHON Y MATEMATICAS
#CON UN RETORNO DE PROMIDIO
def calcular_nivel(python, matematicas):
    return (python + matematicas) / 2

#CREO LA FUNCION PARA EVALUAR EL NIVEL Y LA EXPERIENCIA, CON CONDICIONALES PARA DETERMINAR EL RESULTADO
def evaluar(nivel, experiencia):
    if nivel >= 85 and experiencia:
        return "Acceso Total"
    elif nivel >= 70:
        return "Acceso Limitado"
    else:
        return "Acceso Denegado"

#CREO LA FUNCION PRINCIPAL QUE INTEGRA LAS FUNCIONES ANTERIORES, CON PARAMETROS Y VALORES POR DEFECTO
def sistema_ia(nombre, python, matematicas, experiencia=False):
    nivel = calcular_nivel(python, matematicas)
    resultado = evaluar(nivel, experiencia)
    
#RETORNO UN STRING CON EL NOMBRE DEL USUARIO, SU NIVEL CALCULADO Y EL RESULTADO DE LA EVALUACION
    return f"Usuario: {nombre} | Nivel: {nivel:.2f} | Resultado: {resultado}"


# Pruebas con keyword arguments
print(sistema_ia(nombre="Jose", python=90, matematicas=95, experiencia=True))
print(sistema_ia(nombre="Carlos", python=75, matematicas=70, experiencia=False))
print(sistema_ia(nombre="Luis", python=50, matematicas=60, experiencia=False))