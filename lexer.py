import ply.lex as lex

tokens = (
    'IDENTIFICADOR',
    'PUNTO',
    'IGUAL',
    'NUMERO',
    'PARENTESIS_A',
    'PARENTESIS_C',
    
)

reservadas = {
    'iniciar': 'INICIAR',
    'detener': 'DETENER',
    'activar': 'ACTIVAR',
    'mover': 'MOVER',
    'cerrarGarra': 'CERRAR_GARRA',
    'abrirGarra': 'ABRIR_GARRA',
    'repetir': 'REPETIR',
    'finRepetir': 'FIN_REPETIR',
    'Robot': 'ROBOT',
    'velocidad': 'VELOCIDAD',
    'base': 'BASE',
    'cuerpo': 'CUERPO',
    'garra': 'GARRA',
}

tokens += tuple(reservadas.values())

t_PUNTO = r'\.'
t_IGUAL = r'='
t_PARENTESIS_A = r'\('
t_PARENTESIS_C = r'\)'

def t_NUMERO(t):
    r'\d+'
    t.value = int(t.value)
    return t

# def t_ROB(t):
#     r'Robot(?!.*[%@#])[A-Za-z0-9]*'
#     return t



def t_IDENTIFICADOR(t):
    r'[a-zA-Z][a-zA-Z0-9_]*'
    t.type = reservadas.get(t.value, 'IDENTIFICADOR')
    return t





t_ignore = ' \t'

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"Carácter ilegal '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()
