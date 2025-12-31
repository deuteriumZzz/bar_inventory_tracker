import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_BASE = "http://localhost:8000"

st.title("BarInventory Tracker")

# Функции для API
def get_data(endpoint):
    response = requests.get(f"{API_BASE}/{endpoint}")
    return response.json() if response.status_code == 200 else []

def post_data(endpoint, data):
    response = requests.post(f"{API_BASE}/{endpoint}", json=data)
    return response.json() if response.status_code == 200 else None

# Добавление напитка
st.header("Добавить напиток")
drink_name = st.text_input("Название напитка")
if st.button("Добавить"):
    if post_data("drinks", {"name": drink_name}):
        st.success("Напиток добавлен!")

# Добавление бутылки
st.header("Добавить бутылку")
drinks = get_data("drinks")
if drinks:
    drink_options = {d["name"]: d["id"] for d in drinks}
    selected_drink = st.selectbox("Выберите напиток", list(drink_options.keys()))
    volume = st.number_input("Объём бутылки (мл)", min_value=0.0)
    if st.button("Добавить бутылку"):
        if post_data("bottles", {"drink_id": drink_options[selected_drink], "volume": volume, "remaining": volume}):
            st.success("Бутылка добавлена!")

# Добавление продажи
st.header("Добавить продажу")
bottles = get_data("bottles")
if bottles:
    bottle_options = {f"{b['drink']['name']} (Остаток: {b['remaining']} мл)": b["id"] for b in bottles}
    selected_bottle = st.selectbox("Выберите бутылку", list(bottle_options.keys()))
    amount = st.number_input("Вылитый объём (мл)", min_value=0.0)
    if st.button("Добавить продажу"):
        if post_data("sales", {"bottle_id": bottle_options[selected_bottle], "amount": amount}):
            st.success("Продажа добавлена!")

# Баланс
st.header("Баланс")
balance = get_data("balance")
if balance:
    st.write(f"Всего продано: {balance['total_sold']} мл")
    st.write(f"Всего использовано: {balance['total_used']} мл")
    st.write(f"Баланс: {balance['balance']} мл")
    # График
    fig, ax = plt.subplots()
    ax.bar(["Продано", "Использовано"], [balance["total_sold"], balance["total_used"]])
    st.pyplot(fig)

# Отчёты
st.header("Отчёты")
sales = get_data("sales")
if sales:
    df = pd.DataFrame(sales)
    st.dataframe(df)
