# Prompts

O prompt completo está em [`src/prompt_sistema.txt`](../src/prompt_sistema.txt).

| Decisão | Motivo |
|---|---|
| Usar somente a base | reduzir respostas inventadas |
| Frase definida para falta de informação | deixar o limite claro |
| Total e "pagar primeiro" calculados no código | não depender das contas feitas pela IA |
| Exemplos de recusa | mostrar como agir fora do escopo |
| Temperatura 0 | deixar as respostas mais estáveis |

## Ajustes após os testes
1. **Rodada 1:** a IA respondia "o que pagar primeiro" com uma regra geral e não ligava "luz" a "Energia". Adicionei regras no prompt.
2. **Rodada 2:** o modelo ignorou parte das regras e escolheu a conta errada para pagar primeiro. Concluí que o prompt sozinho não bastava.
3. **Solução:** o código passou a calcular a conta a pagar primeiro, trocar apelidos e recusar juros e investimentos. O prompt ficou mais curto, e o modelo só redige a resposta com os fatos prontos.

Detalhes e respostas reais em [avaliação](04-avaliacao.md).

Essas medidas reduzem o risco de erro no modo IA, mas não garantem que o modelo siga as regras. Por isso é preciso testar.
