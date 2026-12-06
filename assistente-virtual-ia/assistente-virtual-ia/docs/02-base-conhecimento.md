# Base de conhecimento

| Arquivo | Conteúdo |
|---|---|
| `data/contas.csv` | nome, categoria, valor, vencimento e situação de cada conta |
| `data/orientacoes.md` | regras de orientação e limites |

Os dados são fictícios, para não expor informações pessoais no GitHub.

**Uso:** o código lê o CSV, identifica pendências e atrasos e soma os valores. No modo IA, esses fatos e as orientações são enviados ao modelo junto com o prompt. No modo simples, as orientações estão refletidas nas regras do código; o arquivo não é lido.

**Atualização:** edite o CSV (`pago` aceita `sim` ou `nao`; datas no formato AAAA-MM-DD; valores com ponto decimal) e abra o assistente de novo.
