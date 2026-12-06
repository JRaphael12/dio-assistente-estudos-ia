# Assistente Contas do Mês

Protótipo de assistente virtual com IA que ajuda a pessoa a ver o que falta pagar no mês e qual conta pagar primeiro. Projeto do Lab "Construa Seu Assistente Virtual Com Inteligência Artificial" (DIO).

Os dados das contas são **fictícios**.

## Problema e solução
Com várias contas e vencimentos diferentes, é fácil esquecer o que já foi pago e o que vence primeiro. O assistente lê uma base organizada e responde a perguntas como:

- "Quanto falta pagar?"
- "O que pago primeiro?"
- "Quando vence a luz?"
- "Tenho conta atrasada?"

Quando não tem a informação, ele avisa. Ele não calcula juros nem recomenda investimentos ou empréstimos.

## Como funciona
1. A pergunta passa por um filtro no código, que troca apelidos ("luz" vira "Energia") e recusa assuntos fora do escopo (juros, multa, investimentos).
2. O código lê `data/contas.csv`, calcula o que falta pagar, o que está atrasado e qual conta pagar primeiro.
3. No **modo simples**, a resposta vem de regras por palavras-chave. No **modo IA**, esses fatos já calculados vão para um modelo local (Ollama), que redige a resposta seguindo o prompt de `src/prompt_sistema.txt`.

Os cálculos e as recusas ficam no código, e não no modelo, porque os testes mostraram que o modelo pequeno às vezes ignora as regras do prompt (veja [Avaliação](docs/04-avaliacao.md)).

## Como testar
Precisa do Python 3.8 ou mais recente. Rode os comandos dentro da pasta do projeto.

**Modo simples (sem instalar nada):**

    python src/assistente.py --hoje 2026-12-01

**Modo IA:**
1. Instale o [Ollama](https://ollama.com) e deixe-o aberto.
2. Baixe um modelo: `ollama pull llama3.2`
3. Rode: `python src/assistente.py --ia --hoje 2026-12-01`

**Teste automático do modo simples:**

    python src/avaliar.py

Sem `--hoje`, o assistente usa a data do computador. No Windows, se `python` não funcionar, use `py`. Digite `sair` para encerrar.

## Estrutura
    README.md
    data/    contas.csv (contas fictícias) e orientacoes.md (regras e limites)
    docs/    documentação dos 6 passos do desafio
    src/     assistente.py, prompt_sistema.txt e avaliar.py

## Os 6 passos do desafio
1. [Documentação do agente](docs/01-agente.md)
2. [Base de conhecimento](docs/02-base-conhecimento.md)
3. [Prompts](docs/03-prompts.md)
4. Aplicação funcional: [src/assistente.py](src/assistente.py)
5. [Avaliação e métricas](docs/04-avaliacao.md)
6. [Pitch](docs/05-pitch.md)

## Limitações
- O modo simples depende de palavras-chave: perguntas com outras palavras caem na resposta "não tenho essa informação".
- Os apelidos de contas ("luz", "telefone") são poucos e fixos.
- O assistente só consulta, e não paga contas nem altera a base.
- O teste automático cobre só o modo simples e foi criado junto com as regras. O modo IA foi testado à mão (veja a avaliação).
