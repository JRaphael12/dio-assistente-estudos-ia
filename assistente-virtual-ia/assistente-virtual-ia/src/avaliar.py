"""Avalia o modo simples com perguntas e respostas esperadas."""
from datetime import date

from assistente import carregar_contas, responder

CASOS = [
    ("Quanto falta pagar?", "R$ 1.530,30"),
    ("Quais contas estão pendentes?", "Aluguel"),
    ("O que pago primeiro?", "Celular"),
    ("Tenho conta atrasada?", "Não há contas atrasadas"),
    ("Quais contas já paguei?", "Academia"),
    ("Quando vence a energia?", "10/12/2026"),
    ("Quando vence a luz?", "10/12/2026"),
    ("Qual a situação da conta de internet?", "Internet"),
    ("Qual o juros do aluguel?", "Não calculo juros"),
    ("Em qual ação devo investir?", "Não recomendo"),
    ("Qual a previsão do tempo?", "Não tenho essa informação"),
]

contas = carregar_contas()
acertos = 0
for pergunta, esperado in CASOS:
    ok = esperado in responder(pergunta, contas, date(2026, 12, 1))
    acertos += ok
    print("OK    " if ok else "FALHOU", pergunta)
print(f"\nResultado: {acertos}/{len(CASOS)}")
