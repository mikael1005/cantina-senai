# criar_banco.py

import sqlite3
from config import BANCO

con = sqlite3.connect(BANCO)
con.execute("DROP TABLE IF EXISTS alunos")
con.execute("CREATE TABLE alunos (nome TEXT, saldo REAL)")
massa = [
    ("Ana", 0.0), # saldo zero: NÃO pode comprar
    ("Bia", 4.99), # 1 centavo a menos que o suco: Não pode comprar (borda)
    ("Caio", 5.0), # exatamente o preço do suco: Pode comprar (borda)
    ("Duda", 50.0), # saldo normal: Pode comprar
    ("Edu", -2.0), # saldo negativo: dado INVÁLIDO, o sistema não deveria aceitar
]
con.executemany("INSERT INTO alunos VALUES (?, ?)", massa)
con.commit()

total = con.execute("SELECT COUNT(*) FROM alunos").fetchone()[0]

print("Alunos no banco:", total)
for nome, saldo in con.execute("SELECT nome, saldo FROM alunos"):
    print(" ", nome, saldo)

con.close()