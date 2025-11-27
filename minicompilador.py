# ============================================================
#                UNIVERSIDADE: UNIC / DISCIPLINA: CIÊNCIA DA COMPUTAÇÃO
#                             Mini Compilador
# ============================================================
# Nome do Aluno: João Vitor Valente Siqueira de Lima
# Turma: Ciência da Computação
# Professor: Felipe Douglas
# ------------------------------------------------------------
# Arquivo: mini_compilador.py
# Descrição:
#   Implementação simples de um analisador léxico e sintático
#   demonstrando uso de autômatos finitos e autômatos com pilha.
# ============================================================

import re

# ------------------------------------------------------------
# MINI COMPILADOR - Exemplo didático
# ------------------------------------------------------------

# ------------------------------
# 1. ANALISADOR LÉXICO (LEXER)
# ------------------------------
# Reconhece números, identificadores, operadores e parênteses.
# Comentário de exemplo: Este lexer foi estudado por João Vitor Valente.

TOKENS = [
    ("NUMBER", r'\d+'),
    ("ID",     r'[a-zA-Z_][a-zA-Z0-9_]*'),
    ("PLUS",   r'\+'),
    ("MINUS",  r'-'),
    ("MUL",    r'\*'),
    ("DIV",    r'/'),
    ("LPAREN", r'\('),
    ("RPAREN", r'\)'),
    ("SPACE",  r'\s+'),  # ignorado
]

def lexer(code):
    tokens = []
    i = 0

    # Exemplo de comentário personalizado:
    # João Vitor está analisando os caracteres do código.
    while i < len(code):
        match_found = False

        for token_type, pattern in TOKENS:
            regex = re.compile(pattern)
            match = regex.match(code, i)

            if match:
                text = match.group(0)

                if token_type != "SPACE":
                    tokens.append((token_type, text))

                i = match.end()
                match_found = True
                break

        if not match_found:
            raise Exception(f"Erro léxico: caractere inválido '{code[i]}'")

    return tokens


# -----------------------------------
# 2. ANALISADOR SINTÁTICO (PARSER)
# -----------------------------------
# Comentário: João Vitor Valente estudou gramáticas livres de contexto.
#
# Gramática usada:
#
#   EXPR   → TERM ((+|-) TERM)*
#   TERM   → FACTOR ((*|/) FACTOR)*
#   FACTOR → NUMBER | ID | "(" EXPR ")"
#
# A gramática segue o modelo de autômato com pilha.

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        # João Vitor observa o avanço do parser pelos tokens.

    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return ("EOF", "")

    def eat(self, token_type):
        tok = self.peek()
        if tok[0] == token_type:
            self.pos += 1
            return tok
        raise Exception(f"Erro sintático: esperado {token_type}, encontrado {tok[0]}")

    # EXPR → TERM ((+|-) TERM)*
    def expr(self):
        node = self.term()

        while self.peek()[0] in ("PLUS", "MINUS"):
            op = self.eat(self.peek()[0])
            right = self.term()
            node = ("BINOP", op, node, right)
            # João Vitor: aqui construímos um nó binário

        return node

    # TERM → FACTOR ((*|/) FACTOR)*
    def term(self):
        node = self.factor()

        while self.peek()[0] in ("MUL", "DIV"):
            op = self.eat(self.peek()[0])
            right = self.factor()
            node = ("BINOP", op, node, right)
            # João Vitor: multiplicação/divisão também viram nós da AST

        return node

    # FACTOR → NUMBER | ID | "(" EXPR ")"
    def factor(self):
        tok = self.peek()

        if tok[0] == "NUMBER":
            self.eat("NUMBER")
            return ("NUMBER", tok[1])

        if tok[0] == "ID":
            self.eat("ID")
            return ("ID", tok[1])

        if tok[0] == "LPAREN":
            self.eat("LPAREN")
            node = self.expr()
            self.eat("RPAREN")
            return node

        raise Exception(f"Erro sintático: token inesperado", tok)


# ------------------------------
# 3. TESTE DO COMPILADOR
# ------------------------------
# Comentário final:
# Este exemplo foi estudado e adaptado por João Vitor Valente.

code = "3 + 2 * (10 - 4)"

tokens = lexer(code)
print("TOKENS:")
print(tokens)

parser = Parser(tokens)
ast = parser.expr()

print("\nÁRVORE SINTÁTICA (AST):")
print(ast)

