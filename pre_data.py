# librarys
import pandas as pd

df = pd.read_csv('data/sales.csv')

# preparing data
df['data'] = pd.to_datetime(df['data'], errors='coerce')
df['status'] = df['status'].str.lower()
df['recipe'] = (df['quantidade'] * df['preco_unitario']).round(2)
df = df.drop_duplicates()

# saving data as another csv file
df.to_csv('data/sales_prepared.csv', sep=';', decimal=',', index=False)
# reading df as new prepared csv file
df = pd.read_csv('data/sales_prepared.csv', sep=';', decimal=',')

df = df.rename(columns={
    'pedido_id': 'order_id', 'data': 'date','produto': 'product','categoria': 'category','cliente_id': 'customer_id',
    'cidade': 'city','canal': 'channel', 'quantidade': 'quantity', 'preco_unitario': 'unit_price', 'recipe': 'revenue'})

print(df.head())
