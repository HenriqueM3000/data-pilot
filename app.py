import pandas as pd
import plotly.express as px
import streamlit as st
from llm import ask_llm
from metrics import finished_orders, total_recipe, total_orders, average_ticket, unique_customers, cancellation_rate

page = st.sidebar.radio("Menu", ["Painel", "Chat"])

df = pd.read_csv('data/sales_prepared.csv', sep=';', decimal=',', parse_dates=['data'])

if page == "Painel":
    categoria = st.selectbox("Categoria", ["Todas"] + sorted(df['categoria'].unique()))
    if categoria == "Todas":
        filtered_df = df
    else:
        filtered_df = df[df['categoria'] == categoria]
    col1, col2, col3 = st.columns(3)
    col1.metric("Receita Total", f"R$ {total_recipe(filtered_df):,.2f}")
    col2.metric("Pedidos", total_orders(filtered_df))
    col3.metric("Ticket Médio", f"R$ {average_ticket(filtered_df):,.2f}")

    valid = finished_orders(filtered_df)
    valid['mes'] = valid['data'].dt.strftime('%Y-%m')
    monthly = valid.groupby('mes')['recipe'].sum().reset_index().sort_values('mes')
    fig = px.bar(monthly, x='mes', y='recipe', title='Receita por Mês')
    st.plotly_chart(fig, use_container_width=True)

else:
    st.subheader("Chat com os Dados")

    # start chat memory for the first time
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # display previous messages on screen
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    # field to insert new question
    if prompt := st.chat_input("Pergunte sobre as vendas..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.chat_message("user").write(prompt)

        reply = ask_llm(st.session_state.messages, df)

        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.chat_message("assistant").write(reply)