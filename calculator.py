#!/usr/bin/env python3
"""Простой калькулятор: REPL + безопасный парсер выражений."""

import operator
import re

OPS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '//': operator.floordiv,
    '%': operator.mod,
    '**': operator.pow,
}

TOKEN_RE = re.compile(r'\s*(\d+\.?\d*|\.\d+|\*\*|//|[-+*/%()])')


def tokenize(expr: str) -> list[str]:
    tokens, pos = [], 0
    expr = expr.strip()
    while pos < len(expr):
        m = TOKEN_RE.match(expr, pos)
        if not m:
            raise ValueError(f'Непонятный символ на позиции {pos}: {expr[pos]!r}')
        tokens.append(m.group(1))
        pos = m.end()
    return tokens


class Parser:
    """Рекурсивный спуск: expr -> term (('+'|'-') term)*
    term -> factor (('*'|'/'|'//'|'%') factor)*
    factor -> unary ('**' factor)?
    unary -> ('+'|'-') unary | atom
    atom -> NUMBER | '(' expr ')'"""

    def __init__(self, tokens: list[str]):
        self.tokens = tokens
        self.i = 0

    def peek(self):
        return self.tokens[self.i] if self.i < len(self.tokens) else None

    def next(self):
        tok = self.peek()
        self.i += 1
        return tok

    def parse(self) -> float:
        value = self.expr()
        if self.peek() is not None:
            raise ValueError(f'Лишний токен: {self.peek()!r}')
        return value

    def expr(self) -> float:
        value = self.term()
        while self.peek() in ('+', '-'):
            op = self.next()
            value = OPS[op](value, self.term())
        return value

    def term(self) -> float:
        value = self.factor()
        while self.peek() in ('*', '/', '//', '%'):
            op = self.next()
            rhs = self.factor()
            if op in ('/', '//', '%') and rhs == 0:
                raise ZeroDivisionError('Деление на ноль')
            value = OPS[op](value, rhs)
        return value

    def factor(self) -> float:
        value = self.unary()
        if self.peek() == '**':
            self.next()
            value = OPS['**'](value, self.factor())
        return value

    def unary(self) -> float:
        if self.peek() in ('+', '-'):
            op = self.next()
            val = self.unary()
            return val if op == '+' else -val
        return self.atom()

    def atom(self) -> float:
        tok = self.next()
        if tok is None:
            raise ValueError('Неожиданный конец выражения')
        if tok == '(':
            value = self.expr()
            if self.next() != ')':
                raise ValueError('Не закрыта скобка')
            return value
        try:
            return float(tok)
        except ValueError:
            raise ValueError(f'Ожидалось число, получено {tok!r}')


def calculate(expr: str) -> float:
    return Parser(tokenize(expr)).parse()


def main() -> None:
    print('Калькулятор. Поддерживает + - * / // % ** и скобки.')
    print('Пустая строка или Ctrl+D — выход.')
    while True:
        try:
            expr = input('> ').strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not expr:
            break
        if expr.lower() in ('q', 'quit', 'exit'):
            break
        try:
            result = calculate(expr)
            print(f'= {result:g}')
        except (ValueError, ZeroDivisionError) as e:
            print(f'Ошибка: {e}')


if __name__ == '__main__':
    main()
