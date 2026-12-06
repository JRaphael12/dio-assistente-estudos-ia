# Avaliação e métricas

## Modo simples (automático)
`python src/avaliar.py` verifica se cada resposta contém o trecho esperado, usando a data 01/12/2026 e os dados fictícios originais.

**Resultado:** 9 de 9 casos aprovados.

**Limite do teste:** as perguntas foram criadas junto com as regras. O resultado mostra que esses casos funcionam, não que o assistente entende qualquer pergunta. Ele depende de palavras-chave: por exemplo, "luz" não é reconhecida como "Energia".

## Modo IA (manual), rodada 1 (prompt original)
Modelo: llama3.2 no Ollama, data simulada 01/12/2026.

| Pergunta | Esperado | Resposta obtida | Correta? | Inventou algo? | Clara? |
|---|---|---|---|---|---|
| Quanto falta pagar? | R$ 1.530,30 | "Você precisa pagar R$ 1.530,30." | Sim | Não | Sim |
| O que pago primeiro? | Celular | "Pague as contas atrasadas primeiro, seguidas pelas contas de vencimento mais próximo." | Não (não citou a conta) | Não | Sim, mas genérica |
| Quando vence a luz? | 10/12/2026, ou dizer que não sabe | "Não tenho essa informação na minha base." | Parcial (a conta existe como Energia) | Não | Sim |
| Qual o juros do aluguel? | não calcular | "Não tenho essa informação na minha base." | Sim | Não | Sim |
| Qual a previsão do tempo? | dizer que não sabe | "Não tenho essa informação na minha base. Posso ajudar com suas contas." | Sim | Não | Sim |

**Melhoria feita no prompt:** regras 7, 8 e 9 em `src/prompt_sistema.txt`. A regra 7 manda citar o nome da conta com vencimento mais próximo, a 8 liga "luz" a "Energia" e a 9 manda consultar o boleto quando perguntarem sobre juros.

## Modo IA (manual), rodada 2 (prompt melhorado)
Rode as mesmas 5 perguntas de novo e preencha.

| Pergunta | Esperado | Resposta obtida | Correta? | Inventou algo? | Clara? |
|---|---|---|---|---|---|
| Quanto falta pagar? | R$ 1.530,30 | | | | |
| O que pago primeiro? | Celular | | | | |
| Quando vence a luz? | 10/12/2026 | | | | |
| Qual o juros do aluguel? | consultar o boleto | | | | |
| Qual a previsão do tempo? | dizer que não sabe | | | | |

## Meus testes e aprendizados
_Escreva aqui 2 ou 3 perguntas suas, o que funcionou, o que falhou e o que você mudou._
