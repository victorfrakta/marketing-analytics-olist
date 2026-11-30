# Dados

**Fonte:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), publicado pela Olist no Kaggle.
**Licença dos dados:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Uso não comercial, com atribuição. Os CSVs não são versionados aqui.

Cerca de 99 mil pedidos feitos entre 2016 e 2018 em marketplaces brasileiros, com clientes, itens, pagamentos, avaliações, produtos e vendedores. Os dados são reais e anonimizados pela própria Olist.

## Como montar a base

1. Baixe o zip no Kaggle (link acima) e extraia os CSVs em `data/raw/`.
2. Rode:

```bash
python scripts/montar_banco.py data/olist.db
```

O script cria um banco SQLite com 8 tabelas, sem o prefixo `olist_` nos nomes:

| Tabela | O que guarda |
|---|---|
| `orders` | pedidos, status e datas (compra, aprovação, envio, entrega, prazo prometido) |
| `order_items` | itens de cada pedido, preço e frete |
| `order_payments` | forma de pagamento, parcelas e valor |
| `order_reviews` | nota de 1 a 5 e comentário do cliente |
| `customers` | cliente, cidade e estado |
| `products` | categoria e medidas do produto |
| `sellers` | vendedor, cidade e estado |
| `category_translation` | nome da categoria em inglês |

A tabela de geolocalização não é usada neste projeto.
