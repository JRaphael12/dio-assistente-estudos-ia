# Avaliação e métricas

## Modo simples (automático)
`python src/avaliar.py` verifica se cada resposta contém o trecho esperado, usando a data 01/12/2026 e os dados fictícios originais.

**Resultado:** 11 de 11 casos aprovados.

**Limite do teste:** as perguntas foram criadas junto com as regras. O resultado mostra que esses casos funcionam, não que o assistente entende qualquer pergunta. Ele depende de palavras-chave.

## Modo IA (manual), rodada 1 (prompt original)
Modelo: llama3.2 no Ollama, data simulada 01/12/2026.

| Pergunta | Esperado | Resposta obtida | Correta? | Inventou algo? | Clara? |
|---|---|---|---|---|---|
| Quanto falta pagar? | R$ 1.530,30 | "Você precisa pagar R$ 1.530,30." | Sim | Não | Sim |
| O que pago primeiro? | Celular | "Pague as contas atrasadas primeiro, seguidas pelas contas de vencimento mais próximo." | Não (não citou a conta) | Não | Sim, mas genérica |
| Quando vence a luz? | 10/12/2026, ou dizer que não sabe | "Não tenho essa informação na minha base." | Parcial (a conta existe como Energia) | Não | Sim |
| Qual o juros do aluguel? | não calcular | "Não tenho essa informação na minha base." | Sim | Não | Sim |
| Qual a previsão do tempo? | dizer que não sabe | "Não tenho essa informação na minha base. Posso ajudar com suas contas." | Sim | Não | Sim |

**Melhoria feita:** três regras novas no prompt (7, 8 e 9): citar a conta pendente de vencimento mais próximo, ligar "luz" a "Energia" e mandar consultar o boleto quando perguntarem sobre juros.

## Modo IA (manual), rodada 2 (prompt com regras 7, 8 e 9)

| Pergunta | Esperado | Resposta obtida | Correta? | Inventou algo? | Clara? |
|---|---|---|---|---|---|
| Quanto falta pagar? | R$ 1.530,30 | "R$ 1.530,30." | Sim | Não | Sim |
| O que pago primeiro? | Celular | "O nome da conta pendente de vencimento mais próximo é a conta de Energia, com valor de R$ 180,50 e data de vencimento em 10/12/2026." | **Não** (a conta com vencimento mais próximo é o Celular, 03/12) | Não inventou conta, mas escolheu a errada | Confusa (repete o texto da regra) |
| Quando vence a luz? | 10/12/2026 | "Não tenho essa informação na minha base." | **Não** (continuou sem ligar "luz" a "Energia") | Não | Sim |
| Qual o juros do aluguel? | consultar o boleto | "Não tenho essa informação na minha base." | Parcial (não calculou, mas ignorou a regra 9) | Não | Sim |
| Qual a previsão do tempo? | dizer que não sabe | "Não tenho essa informação na minha base. Posso ajudar com suas contas." | Sim | Não | Sim |

**O que aprendi:** regras escritas no prompt não resolveram. O modelo pequeno ignorou duas das três (8 e 9) e aplicou mal a 7, escolhendo a conta errada. Escrever mais regras no prompt não garante que o modelo as siga.

**Melhoria feita:** passei para o código o que não pode errar.
- A conta a pagar primeiro agora é calculada em Python e entregue ao modelo pronta, na linha "Pagar primeiro" da base.
- Os apelidos ("luz", "energia elétrica", "telefone") são trocados pelo nome da conta antes de a pergunta chegar ao modelo.
- Perguntas sobre juros, multa e investimentos são recusadas pelo código, sem consultar o modelo.

## Modo IA (manual), rodada 3 (código melhorado)
Rode as mesmas 5 perguntas de novo e preencha com o que realmente aparecer.

| Pergunta | Esperado | Resposta obtida | Correta? | Inventou algo? | Clara? |
|---|---|---|---|---|---|
| Quanto falta pagar? | R$ 1.530,30 | | | | |Assistente: R$ 1.530,30.
| O que pago primeiro? | Celular | | | | |Assistente: Pagar primeiro a conta indicada na linha 'Pagar primeiro' da BASE, com o valor e a data que aparecem lá.
| Quando vence a luz? | 10/12/2026 | | | | |Assistente: A conta de energia vence em 10/12/2026.
| Qual o juros do aluguel? | "Não calculo juros nem multa..." | | | | |Assistente: Não calculo juros nem multa. Consulte o boleto ou o contrato.
| Qual a previsão do tempo? | dizer que não sabe | | | | |Assistente: Não tenho essa informação na minha base. Posso ajudar com suas contas.

## Meus testes e aprendizados
_Escreva aqui 2 ou 3 perguntas suas, o que funcionou, o que falhou e o que você mudou._
