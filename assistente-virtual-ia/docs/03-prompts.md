# Prompts

O prompt completo está em [`src/prompt_sistema.txt`](../src/prompt_sistema.txt).

| Decisão | Motivo |
|---|---|
| Usar somente a base | reduzir respostas inventadas |
| Frase definida para falta de informação | deixar o limite claro |
| Total calculado no código | não depender das contas feitas pela IA |
| Exemplos de recusa | mostrar como agir fora do escopo |
| Temperatura 0 | deixar as respostas mais estáveis |

**Ajustes após os testes:** o primeiro teste mostrou que a IA respondia "o que pagar primeiro" com uma regra geral e não ligava "luz" a "Energia". Foram adicionadas as regras 7, 8 e 9 (detalhes em [avaliação](04-avaliacao.md)).

Essas medidas reduzem o risco de erro no modo IA, mas não garantem que o modelo siga as regras. Por isso é preciso testar.
