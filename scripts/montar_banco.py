"""Monta o banco SQLite do projeto a partir dos CSVs do Olist.

Uso:
    python scripts/montar_banco.py data/olist.db            # base completa
    python scripts/montar_banco.py data/amostra.db 6000     # amostra de 6.000 pedidos (semente fixa)

Os CSVs devem estar em data/raw (veja data/README.md) ou na pasta indicada em OLIST_CSV.
"""
import csv, sqlite3, random, os, sys
import pathlib
SRC=os.environ.get('OLIST_CSV', str(pathlib.Path(__file__).resolve().parent.parent/'data'/'raw'))
def rows(f):
    with open(os.path.join(SRC,f),encoding='utf-8-sig') as fh: return list(csv.DictReader(fh))
def build(out, n_orders=None, seed=42):
    if os.path.exists(out): os.remove(out)
    orders=rows('olist_orders_dataset.csv')
    if n_orders:
        random.Random(seed).shuffle(orders); orders=sorted(orders[:n_orders], key=lambda r:r['order_purchase_timestamp'])
    oid={o['order_id'] for o in orders}; cid={o['customer_id'] for o in orders}
    items=[r for r in rows('olist_order_items_dataset.csv') if r['order_id'] in oid]
    pays=[r for r in rows('olist_order_payments_dataset.csv') if r['order_id'] in oid]
    revs=[r for r in rows('olist_order_reviews_dataset.csv') if r['order_id'] in oid]
    custs=[r for r in rows('olist_customers_dataset.csv') if r['customer_id'] in cid]
    pid={r['product_id'] for r in items}; sid={r['seller_id'] for r in items}
    prods=[r for r in rows('olist_products_dataset.csv') if r['product_id'] in pid]
    sells=[r for r in rows('olist_sellers_dataset.csv') if r['seller_id'] in sid]
    trans=rows('product_category_name_translation.csv')
    db=sqlite3.connect(out); c=db.cursor()
    def tbl(name, data, cols, types):
        c.execute('CREATE TABLE %s (%s)'%(name, ', '.join('%s %s'%(k,t) for k,t in zip(cols,types))))
        def conv(v,t):
            if v=='' : return None
            return float(v) if t=='REAL' else int(float(v)) if t=='INTEGER' else v
        c.executemany('INSERT INTO %s VALUES (%s)'%(name, ','.join('?'*len(cols))), [[conv(r[k],t) for k,t in zip(cols,types)] for r in data])
    tbl('orders',orders,['order_id','customer_id','order_status','order_purchase_timestamp','order_approved_at','order_delivered_carrier_date','order_delivered_customer_date','order_estimated_delivery_date'],['TEXT']*8)
    tbl('order_items',items,['order_id','order_item_id','product_id','seller_id','shipping_limit_date','price','freight_value'],['TEXT','INTEGER','TEXT','TEXT','TEXT','REAL','REAL'])
    tbl('order_payments',pays,['order_id','payment_sequential','payment_type','payment_installments','payment_value'],['TEXT','INTEGER','TEXT','INTEGER','REAL'])
    tbl('order_reviews',revs,['review_id','order_id','review_score','review_comment_title','review_comment_message','review_creation_date','review_answer_timestamp'],['TEXT','TEXT','INTEGER','TEXT','TEXT','TEXT','TEXT'])
    tbl('customers',custs,['customer_id','customer_unique_id','customer_zip_code_prefix','customer_city','customer_state'],['TEXT']*5)
    pc=['product_id','product_category_name','product_name_lenght','product_description_lenght','product_photos_qty','product_weight_g','product_length_cm','product_height_cm','product_width_cm']
    tbl('products',prods,pc,['TEXT','TEXT']+['INTEGER']*7)
    tbl('sellers',sells,['seller_id','seller_zip_code_prefix','seller_city','seller_state'],['TEXT']*4)
    tbl('category_translation',trans,['product_category_name','product_category_name_english'],['TEXT','TEXT'])
    db.commit(); c.execute('VACUUM'); db.close()
    print(out, os.path.getsize(out)//1024,'KB', len(orders),'pedidos', len(items),'itens')
if __name__=='__main__':
    build(sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else None)
