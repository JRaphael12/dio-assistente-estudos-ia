"""Assistente Contas do Mês.

Modo simples (padrão): responde por palavras-chave, sem instalar nada.
Modo IA (--ia): usa um modelo local no Ollama para redigir a resposta.

Em ambos os modos, o código cuida do que não pode errar: cálculos, apelidos
das contas ("luz" = Energia) e recusas de assuntos fora do escopo.
"""
import argparse
import csv
import json
import re
import unicodedata
import urllib.request
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NAO_SEI = ("Não tenho essa informação na minha base. Posso mostrar: contas pendentes, "
           "contas atrasadas, total a pagar, contas pagas ou o que pagar primeiro.")

# Apelidos: o que a pessoa diz -> nome da conta na base.
SINONIMOS = [
    (r"\benergia el[eé]trica\b", "energia"),
    (r"\bluz\b", "energia"),
    (r"\btelefone\b", "celular"),
]


def carregar_contas(caminho=RAIZ / "data" / "contas.csv"):
    with open(caminho, encoding="utf-8") as arquivo:
        contas = list(csv.DictReader(arquivo))
    for c in contas:
        c["valor"] = float(c["valor"])
        c["vencimento"] = date.fromisoformat(c["vencimento"])
        c["pago"] = c["pago"].strip().lower() == "sim"
    return contas


def normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(l for l in texto if unicodedata.category(l) != "Mn")


def aplicar_sinonimos(pergunta):
    for padrao, nome in SINONIMOS:
        pergunta = re.sub(padrao, nome, pergunta, flags=re.IGNORECASE)
    return pergunta


def fora_do_escopo(pergunta):
    """Recusas fixas, decididas pelo código e não pelo modelo."""
    p = normalizar(pergunta)
    if re.search(r"\b(invest\w*|invist\w*|acao|acoes|cripto\w*|emprestimo\w*)\b", p):
        return "Não recomendo investimentos, empréstimos ou produtos financeiros."
    if re.search(r"\b(juros|multa)\b", p):
        return "Não calculo juros nem multa. Consulte o boleto ou o contrato."
    return None


def reais(valor):
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def descrever(c):
    return f"- {c['nome']}: {reais(c['valor'])}, vence em {c['vencimento']:%d/%m/%Y}"


def listar(titulo, contas, vazio):
    return "\n".join([titulo] + [descrever(c) for c in contas]) if contas else vazio


def responder(pergunta, contas, hoje):
    pergunta = aplicar_sinonimos(pergunta)
    p = normalizar(pergunta)
    palavras = set(re.findall(r"\w+", p))
    pendentes = sorted((c for c in contas if not c["pago"]), key=lambda c: c["vencimento"])
    atrasadas = [c for c in pendentes if c["vencimento"] < hoje]

    # Assuntos fora do escopo vêm primeiro, para não inventar resposta.
    recusa = fora_do_escopo(pergunta)
    if recusa:
        return recusa
    for c in contas:
        if normalizar(c["nome"]) in palavras:
            situacao = "paga" if c["pago"] else "pendente"
            return f"{descrever(c)[2:]}. Situação: {situacao}."
    if re.search(r"primeiro|priori", p):
        if not pendentes:
            return "Não há contas pendentes."
        return "Sugestão: pague primeiro esta conta.\n" + descrever(pendentes[0])
    if re.search(r"atrasad|vencid", p):
        return listar("Contas atrasadas:", atrasadas, "Não há contas atrasadas.")
    if re.search(r"total|quanto", p) and re.search(r"falta|pagar|devo|pendente", p):
        return f"Falta pagar {reais(sum(c['valor'] for c in pendentes))}."
    if re.search(r"pendente|falta|a pagar", p):
        return listar("Contas pendentes:", pendentes, "Não há contas pendentes.")
    if palavras & {"pagas", "paguei"}:
        return listar("Contas pagas:", [c for c in contas if c["pago"]], "Nenhuma conta paga.")
    return NAO_SEI


def montar_contexto(contas, hoje):
    """Entrega ao modelo os fatos já calculados."""
    linhas = [f"Data de hoje: {hoje:%d/%m/%Y}"]
    for c in contas:
        if c["pago"]:
            situacao = "paga"
        else:
            situacao = "atrasada" if c["vencimento"] < hoje else "pendente"
        linhas.append(f"{descrever(c)} ({situacao})")
    pendentes = sorted((c for c in contas if not c["pago"]), key=lambda c: c["vencimento"])
    if pendentes:
        linhas.append("Pagar primeiro: " + descrever(pendentes[0])[2:])
    total = sum(c["valor"] for c in pendentes)
    linhas.append(f"Total que falta pagar: {reais(total)}")
    linhas.append((RAIZ / "data" / "orientacoes.md").read_text(encoding="utf-8"))
    return "\n".join(linhas)


def responder_com_ia(pergunta, contas, hoje, modelo):
    pergunta = aplicar_sinonimos(pergunta)
    recusa = fora_do_escopo(pergunta)
    if recusa:
        return recusa
    prompt = (RAIZ / "src" / "prompt_sistema.txt").read_text(encoding="utf-8")
    corpo = {
        "model": modelo,
        "stream": False,
        "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": prompt + "\n\nBASE:\n" + montar_contexto(contas, hoje)},
            {"role": "user", "content": pergunta},
        ],
    }
    pedido = urllib.request.Request(
        "http://localhost:11434/api/chat",
        data=json.dumps(corpo).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(pedido, timeout=120) as resposta:
        return json.load(resposta)["message"]["content"]


def main():
    args = argparse.ArgumentParser(description="Assistente Contas do Mês")
    args.add_argument("--ia", action="store_true", help="usar o Ollama")
    args.add_argument("--modelo", default="llama3.2")
    args.add_argument("--hoje", type=date.fromisoformat, default=date.today())
    opcoes = args.parse_args()
    contas = carregar_contas()
    print("Assistente Contas do Mês. Digite 'sair' para encerrar.")
    while True:
        pergunta = input("\nVocê: ").strip()
        if normalizar(pergunta) == "sair":
            break
        if not pergunta:
            continue
        if opcoes.ia:
            try:
                texto = responder_com_ia(pergunta, contas, opcoes.hoje, opcoes.modelo)
            except OSError as erro:
                texto = f"Não consegui falar com o Ollama ({erro}). Confira se ele está aberto."
        else:
            texto = responder(pergunta, contas, opcoes.hoje)
        print("Assistente:", texto)


if __name__ == "__main__":
    main()
