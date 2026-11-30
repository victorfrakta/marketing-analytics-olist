# Marketing analytics com dados reais de e-commerce (Olist)

Projeto de análise de dados aplicada a marketing, construído etapa por etapa durante a minha formação em dados. Cada etapa responde a uma pergunta de negócio com a base pública do Olist, um marketplace brasileiro com cerca de 99 mil pedidos reais (2016 a 2018).

**Autor:** Victor Freitas, profissional de marketing com mais de 5 anos em marca, mídia paga e CRM, em transição para marketing analytics.  
**Ferramentas:** SQL (SQLite), Python (pandas) e Power BI, nesta ordem.  
**Como é feito:** veja [docs/como-este-projeto-e-feito.md](docs/como-este-projeto-e-feito.md).

## Progresso

| Etapa | Pergunta | Status |
|---|---|---|
| O1 | Os 10 pedidos entregues mais recentes: Quais foram os últimos pedidos entregues da loja? | a fazer |
| O2 | Pedidos por status: Quantos pedidos existem em cada status (entregue, enviado, cancelado...)? | a fazer |
| O3 | Onde estão os clientes: Quais estados têm pelo menos 100 clientes? | a fazer |
| O4 | Receita, preço médio e frete médio: Quanto a loja vendeu em produtos, qual o preço médio por item e qual o frete médio? | a fazer |
| O5 | Top 10 categorias por receita: Quais categorias de produto trazem mais receita? | a fazer |
| O6 | Receita que some sem LEFT JOIN: Quanto da receita ficou de fora do ranking de categorias da missão anterior? | a fazer |
| O7 | Taxa de entregas atrasadas: Que porcentagem dos pedidos entregues chegou depois da data prometida? | a fazer |
| O8 | Atraso derruba a nota?: Pedidos atrasados recebem nota pior do que os entregues no prazo? | a fazer |
| O9 | Top 3 categorias em SP, RJ e MG: As categorias campeãs mudam de um estado para outro? | a fazer |
| O10 | Pedidos e receita por mês: Como pedidos e receita evoluíram mês a mês entre jan/2017 e ago/2018? | a fazer |
| O11 | Fechamento da etapa SQL: 3 insights e 1 recomendação: Se a diretoria da loja te desse 2 minutos, o que você diria? | a fazer |

Próximas etapas: limpeza e análise em Python (pandas), testes estatísticos e um dashboard em Power BI.

## Como reproduzir

```bash
pip install -r requirements.txt
# baixe os CSVs (veja data/README.md) e monte a base
python scripts/montar_banco.py data/olist.db
sqlite3 data/olist.db < sql/01_pedidos_recentes.sql
```

## Dados e licença

Dados: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), licença CC BY-NC-SA 4.0. Código: MIT. Nenhum dado pessoal identificável é usado.
