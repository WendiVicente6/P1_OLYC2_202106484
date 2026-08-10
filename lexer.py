import ply.lex as lex


reservadas = {
    'let' : 'LET',
    'mut' : 'MUT',
    'fn' : 'FN',
    'return' : 'RETURN',
    'if' : 'IF',
    'else' : 'ELSE',
    'while' : 'WHILE',
    'loop' : 'LOOP',
    'match' : 'MATCH',
    'break' : 'BREAK',
    'continue' : 'CONTINUE',
    'struct' : 'STRUCT',
    'true' : 'TRUE',
    'false' : 'FALSE',
    'i32' : 'I32',
    'f64' : 'F64',
    'bool' : 'BOOL',
    'char' : 'CHAR',
    'string' : 'STRING_TYPE',
}

tokens = [
    'DECIMAL',
    'CARACTERES',
    'CADENAS',
    'NUMBER',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'LPAREN',
    'RPAREN',
    'LLLAVE',
    'RLLAVE',
    'LCORCHE',
    'RCORCHE',
    'IDENTIFIER', #Reglas y case sensitive
    'COMMENT',
    'BLOQUE_COMENTARIO'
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
    'FLECHA',
    'DOBLE_FLECHA',
    'RANGO',
    'AMPERSAND',
    'PUNTO_COMA',
    'COMA',
    'DOS_PUNTOS',
    'PUNTO',
] + list(reservadas.values())

t_SUM_ASIG = r'\+='
t_RES_ASIG = r'-='
t_MULT_ASIG = r'\*='
t_DIV_ASIG = r'/='
t_MOD_ASIG = r'%='
t_IGUALDAD  = r'=='
t_DESIGUALDAD = r'!='
t_MENOR_IGUAL = r'<='
t_MAYOR_IGUAL = r'\>='
t_CONJUNCION = r'&&'
t_DISYUNCION = r'\|\|'
t_FLECHA = r'->'
t_DOBLE_FLECHA = r'=>'
t_RANGO = r'\.\.'
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LLLAVE = r'\{'
t_RLLAVE = r'\}'
t_LCORCHE = r'\['
t_RCORCHE = r'\]' 
t_ASIG_SIMPLE = r'\='
t_MENOR = r'<'
t_MAYOR = r'>'
t_AMPERSAND = r'&'
t_NEGACION = r'!'
t_PUNTO_COMA = r';'
t_COMA = r','
t_DOS_PUNTOS = r':'
t_PUNTO = r'\.'

#ignorar
t_ignore = ' \t\r'

def t_COMMENT(t):
    r'//[^\n]*'
    pass

def t_BLOQUE_COMENTARIO(t):
    r'/\*[\s\S]*?\*/'
    t.lexer.lineno += t.value.count('\n')
    pass

def t_DECIMAL(t):
    r'((\d+\.\d*)|(\.\d+))([eE][+-]?\d+)?'
    t.value = float(t.value)
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_CADENAS(t):
    r'"([^"\\]|\\.)*"'
    contenido = t.value[1:-1] #Elimina comillas externas

    #proceso de secuencia de escape
    try:
        t.value = bytes(contenido, "utf-8").decode("unicode_escape")
    except UnicodeDecodeError:
        raise ValueError(
            f'Cadena con secuencia de escape inválida:{t.value}'
        )
    return t

def t_CARACTERES(t):
    r"'([^'\\]|\\.)'"
    contenido = t.value[1:-1]
    try:
        contenido = bytes(
            contenido,
            'utf-8'
        ).decode('unicode_escape')
    except UnicodeDecodeError:
        raise ValueError(
            f'Caracter con secuencia de escape inválida:{t.value}'
        )
    if len(contenido)!=1:
        raise ValueError(
            f'Literal char invalida:{t.value}'
        )
    t.value=contenido
    return t

def t_IDENTIFIER(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = reservadas.get(t.value, 'IDENTIFIER')
    return t

def t_salto(t):
    r'\n+'
    t.lexer.lineno += len(t.value)   

#ERRO LEXICO
def columna(input_text,token):
    last_cr = input_text.rfind('\n',0,token.lexpos)
    if last_cr < 0:
        last_cr = 0
    return token.lexpos - last_cr

def t_error(t):
    columna = columna(t.lexer.lexdata,t)
    print(
        f'[Error Lexico]'
        f'Linea{t.lineno},'
        f'Columna{columna}'
    )
    print(
        f"Caracter no reconocido: '{t.value[0]}'"
    )

    t.lexer.skip(1)

lexer = lex.lex()

def tokenize(source_code): 
    lexer.lineno = 1 
    lexer.input(source_code) 
    result = [] 
    for token in lexer: 
        result.append(token) 
    return result

if __name__ == '__main__':
    codigo = r''' 
    fn main() {
    let edad: i32 = 20;
    let nombre = String::from("Ana");

    if edad >= 18 {
        println!("{}", nombre);
    }
}
    ''' 
    lexer.lineno = 0
    lexer.input(codigo) 
    print("\nTOKENS:\n") 
    for token in lexer: 
        print( f"{token.lineno:3} | "
               f"{token.type:15} | " 
               f"{repr(token.value)}" 
        )