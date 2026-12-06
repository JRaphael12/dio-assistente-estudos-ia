# Assistente Contas do Mês

Protótipo de assistente virtual que ajuda a ver o que falta pagar e a decidir qual conta pagar primeiro. Os dados são **fictícios**.

## Como testar
Precisa do Python 3.8 ou mais recente. Rode os comandos na pasta do projeto.

    python src/assistente.py --hoje 2026-12-01
    python src/avaliar.py

Sem `--hoje`, o assistente usa a data do computador.

### Modo com IA
1. Instale o [Ollama](https://ollama.com).
2. Baixe um modelo: `ollama pull llama3.2`
3. Rode: `python src/assistente.py --ia --hoje 2026-12-01`

O modo padrão usa regras por palavras-chave e **não usa IA generativa**. A IA é usada somente com `--ia`.

## Estrutura
- `data/`: base de conhecimento
- `src/`: aplicação, prompt e avaliação
- `docs/`: os documentos do desafio

## Documentação
1. [Agente](docs/01-agente.md)
2. [Base de conhecimento](docs/02-base-conhecimento.md)
3. [Prompts](docs/03-prompts.md)
4. Aplicação: [código](src/assistente.py)
5. [Avaliação e métricas](docs/04-avaliacao.md)
6. [Pitch](docs/05-pitch.md)
