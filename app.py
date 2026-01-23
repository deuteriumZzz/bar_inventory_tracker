import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

API_BASE = "http://localhost:8000"

def get_data(endpoint):
    try:
        response = requests.get(f"{API_BASE}/{endpoint}")
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Ошибка при получении {endpoint}: {e}")
        return []

# --- Стили ---
st.set_page_config(page_title="Bar Inventory Tracker", layout="wide")
st.title("📊 Барный Инвентаризационный Трекер")

# --- Боковая панель ---
st.sidebar.header("Управление")
tab = st.sidebar.radio("Навигация", ["Добавить напиток", "Добавить бутылку", "Сделать продажу", "Отчёты"])

# --- 1. Добавить напиток ---
if tab == "Добавить напиток":
    st.subheader("➕ Добавить новый напиток")
    name = st.text_input("Название напитка")
    if st.button("Добавить"):
        if name.strip():
            response = requests.post(f"{API_BASE}/drinks/", json={"name": name})
            if response.status_code == 200:
                st.success(f"Напиток '{name}' добавлен!")
            else:
                st.error("Ошибка: напиток с таким именем уже существует.")
        else:
            st.warning("Введите название напитка")

# --- 2. Добавить бутылку ---
elif tab == "Добавить бутылку":
    st.subheader("➕ Добавить новую бутылку")
    drinks = get_data("drinks")
    if not drinks:
        st.warning("Сначала добавьте напитки в разделе 'Добавить напиток'")
    else:
        drink_options = {d["name"]: d["id"] for d in drinks}
        selected_drink_name = st.selectbox("Выберите напиток", list(drink_options.keys()))
        volume = st.number_input("Объём бутылки (мл)", min_value=100, value=750, step=50)

        if st.button("Добавить бутылку"):
            drink_id = drink_options[selected_drink_name]
            response = requests.post(f"{API_BASE}/bottles/", json={
                "drink_id": drink_id,
                "volume": volume
            })
            if response.status_code == 200:
                st.success(f"Бутылка {selected_drink_name} ({volume} мл) добавлена!")
            else:
                st.error("Ошибка при добавлении бутылки")

# --- 3. Сделать продажу ---
elif tab == "Сделать продажу":
    st.subheader("💰 Сделать продажу")
    bottles = get_data("bottles")
    if not bottles:
        st.warning("Сначала добавьте бутылки")
    else:
        bottle_options = {
            f"{b['drink']['name']} (Остаток: {b['remaining']:.1f} мл)": b["id"]
            for b in bottles if b["remaining"] > 0
        }
        if not bottle_options:
            st.warning("Нет бутылок с остатком")
        else:
            selected_bottle = st.selectbox("Выберите бутылку", list(bottle_options.keys()))
            amount = st.number_input("Объём проданного (мл)", min_value=1.0, max_value=100.0, step=0.5)

            if st.button("Сделать продажу"):
                bottle_id = bottle_options[selected_bottle]
                response = requests.post(f"{API_BASE}/sales/", json={
                    "bottle_id": bottle_id,
                    "amount": amount
                })
                if response.status_code == 200:
                    st.success("Продажа успешно зарегистрирована!")
                else:
                    error = response.json().get("detail", "Неизвестная ошибка")
                    st.error(f"Ошибка: {error}")

# --- 4. Отчёты ---
elif tab == "Отчёты":
    st.subheader("📈 Отчёты и аналитика")

    bottles = get_data("bottles")
    sales = get_data("sales")

    if not bottles or not sales:
        st.info("Нет данных для отчётов. Добавьте напитки, бутылки и продажи.")
    else:
        # Сводка
        total_bottles = len(bottles)
        total_sold = sum(s["amount"] for s in sales)
        total_remaining = sum(b["remaining"] for b in bottles)
        total_initial = sum(b["volume"] for b in bottles)
        usage_rate = (total_sold / total_initial * 100) if total_initial > 0 else 0

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Всего бутылок", total_bottles)
        col2.metric("Продано всего", f"{total_sold:.1f} мл")
        col3.metric("Осталось", f"{total_remaining:.1f} мл")
        col4.metric("Использование", f"{usage_rate:.1f}%")

        # График продаж по напиткам
        df_sales = pd.DataFrame(sales)
        drink_names = {d["id"]: d["name"] for d in get_data("drinks")}
        df_sales["drink_name"] = df_sales["bottle_id"].map(lambda x: drink_names.get(x, "Неизвестно"))
        sales_by_drink = df_sales.groupby("drink_name")["amount"].sum().reset_index()

        if not sales_by_drink.empty:
            fig = px.bar(
                sales_by_drink,
                x="drink_name",
                y="amount",
                title="Продажи по напиткам",
                labels={"amount": "Объём проданного (мл)", "drink_name": "Нап
