import ply.yacc as yacc
from lexer import tokens

resultados = []

def p_declaracion_robot(p):
    '''linea : ROBOT IDENTIFICADOR
                | ROBOT NUMERO IDENTIFICADOR'''
    # p[1] es 'Robot', 'Robot4', etc.
    pass



def p_accion_sin_parametro(p):
    '''linea : IDENTIFICADOR PUNTO INICIAR PARENTESIS_A PARENTESIS_C
                | IDENTIFICADOR PUNTO DETENER PARENTESIS_A PARENTESIS_C
                | IDENTIFICADOR PUNTO ACTIVAR PARENTESIS_A PARENTESIS_C
                | IDENTIFICADOR PUNTO MOVER PARENTESIS_A PARENTESIS_C
                | IDENTIFICADOR PUNTO CERRAR_GARRA PARENTESIS_A PARENTESIS_C
                | IDENTIFICADOR PUNTO ABRIR_GARRA PARENTESIS_A PARENTESIS_C
                | IDENTIFICADOR PUNTO REPETIR PARENTESIS_A PARENTESIS_C
                | IDENTIFICADOR PUNTO FIN_REPETIR PARENTESIS_A PARENTESIS_C'''
    #resultados.append(("✅ Válida", "Acción sin parámetro"))
    pass

def p_accion_con_parametro(p):
    '''linea : IDENTIFICADOR PUNTO VELOCIDAD IGUAL NUMERO
                | IDENTIFICADOR PUNTO BASE IGUAL NUMERO
                | IDENTIFICADOR PUNTO CUERPO IGUAL NUMERO
                | IDENTIFICADOR PUNTO GARRA IGUAL NUMERO'''
    #resultados.append(("✅ Válida", "Acción con parámetro"))
    pass

def p_error(p):
    resultados.append(("❌ Inválida", "Sintaxis no reconocida"))

parser = yacc.yacc()

def analizar_linea(linea):
    global resultados
    resultados = []
    parser.parse(linea)
    if resultados:  # solo si hay errores
        return resultados[0]  # devuelve la tupla ("❌ Inválida", "Sintaxis no reconocida")
    return None  # si no hubo errores, no devuelve nada

