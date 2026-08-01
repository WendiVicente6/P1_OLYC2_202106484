import ply.lex as lex

tokens = (
    'NUMBER',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'LPAREN',
    'RPAREN',
    'IDENTIFIER', #Reglas y case sensitive
    'COMMENT',
    'TYPE',
    'BLOQUE',
    'ASIG_SIMPLE',
    'SUM_ASIG',
    'RES_ASIG',
    'MULT_ASIG',
    'DIV_ASIG',
    'MOD_ASIG',
    'IGUALDAD',
    'DESIGUALDAD',
    'MENOR',
    'MAYOR',
    'MENOR_IGUAL',
    'MAYOR_IGUAL',
    'NEGACION',
    'CONJUNCION',
    'DISYUNCION',
)

#PALABRAS RESERVADAS
#--- fn, let, if, while, struct, return, ...

t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_ASIG_SIMPLE = r'\='
t_SUM_ASIG = r'\+='
t_RES_ASIG = r'\-='
t_MULT_ASIG = r'\*='
t_DIV_ASIG = r'\/='
t_MOD_ASIG = r'\%='
t_IGUALDAD  = r'=='
t_DESIGUALDAD = r'!='
t_MENOR = r'<'
t_MAYOR = r'>'
t_MENOR_IGUAL = r'<='
t_MAYOR_IGUAL = r'\>='
t_NEGACION = r'!'
t_CONJUNCION = r'&&'
t_DISYUNCION = r'\|\|'



#ignorar
t_ignore = ' \t'


# Regla con lógica: un número puede tener varios dígitos, y queremos
# convertirlo de string a int antes de devolverlo.
def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# Qué hacer si aparece un carácter que ninguna regla reconoce
def t_error(t):
    print(f"Carácter ilegal: {t.value[0]!r}")
    t.lexer.skip(1)


# Con todo lo anterior ya definido arriba (por convención de nombres
# t_...), construimos el lexer:
lexer = lex.lex()


if __name__ == '__main__':
    data = "3 + += 4 * (2 - 1) > ||"

    lexer.input(data)  # le damos el texto a analizar

    print(f"Entrada: {data!r}\n")
    print("Tokens reconocidos:")
    for tok in lexer:
        # tok.type  -> nombre del token (ej. 'NUMBER')
        # tok.value -> valor concreto (ej. 3)
        print(f"  {tok.type:<8} {tok.value}")