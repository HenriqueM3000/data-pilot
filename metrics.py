import pandas as pd

# loading prepared data
df = pd.read_csv('data/sales_prepared.csv', sep=';', decimal=',')

# print(df.head())

# func to filter finished orders
def finished_orders(df):
    return df[df['status'] == 'concluido'].copy()
# func to calculate total recipe (metric)
def total_recipe(df):
    valid = finished_orders(df)
    return valid['recipe'].sum()
# func to calculate total orders (metric)
def total_orders(df):
    valid = finished_orders(df)
    return valid.shape[0]
# func to calculate average ticket (metric)
def average_ticket(df):
    orders = total_orders(df)
    if orders == 0:
        return 0
    return total_recipe(df) / orders
# func to calculate cancellation rate (metric)
def cancellation_rate(df):
    total = df.shape[0]
    if total == 0:
        return 0
    cancelled = df[df['status'] == 'cancelado'].shape[0]
    return (cancelled / total) * 100
# func to calculate unique customers (metric)
def unique_customers(df):
    valid = finished_orders(df)
    return valid['cliente_id'].nunique()

def average_revenue_per_customer(df):
    customers = unique_customers(df)
    if customers == 0:
        return 0
    return total_recipe(df) / customers

if __name__ == '__main__':
    total = total_recipe(df)
    orders = total_orders(df)
    average = average_ticket(df)
    cancellation = cancellation_rate(df)
    unique = unique_customers(df)

#print(total,"\n",orders,"\n",average,"\n",cancellation,"\n",unique,"\n")

