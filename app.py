import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

# Настройки страницы
st.set_page_config(page_title="Bar Inventory Tracker", layout="wide")
st.title("🍸 Bar Inventory Tracker")

# Конфигурация API
API_URL = "http://localhost:8000"

# Кэширование данных (60 секунд)
@st.cache_data(ttl=60)
def get_drinks():
    response = requests.get(f"{API_URL}/drinks")
    return response.json() if response.status_code == 200 else []

@st.cache_data(ttl=60)
def get_bottles():
    response = requests.get(f"{API_URL}/bottles")
    return response.json() if response.status_code == 200 else []

@st.cache_data(ttl=60)
def get_sales():
    response = requests.get(f"{API_URL}/sales")
    return response.json() if response.status_code == 200 else []

# Получаем данные
drinks = get_drinks()
bottles = get_bottles()
sales = get_sales()

# Создаем маппинг напитков
drink_map = {d["id"]: d["name"] for d in drinks}

# Вкладки
tab1, tab2, tab3, tab4 = st.tabs(["📝 Добавить напиток", "📦 Добавить бутылку", "💰 Сделать продажу", "📊 Анализ"])

# --- Вкладка 1: Добавить напиток ---
with tab1:
    st.subheader("Добавить новый напиток")
    drink_name = st.text_input("Название напитка")
    drink_category = st.text_input("Категория (опционально)")
    if st.button("Добавить напиток"):
        if drink_name.strip():
            response = requests.post(f"{API_URL}/drinks", json={
                "name": drink_name.strip(),
                "category": drink_category.strip() if drink_category else None
            })
            if response.status_code == 200:
                st.success(f"Напиток '{drink_name}' добавлен!")
                st.cache_data.clear()  # Сброс кэша
                st.rerun()
            else:
                st.error("Ошибка добавления напитка.")
        else:
            st.warning("Введите название напитка.")

# --- Вкладка 2: Добавить бутылку ---
with tab2:
    st.subheader("Добавить новую бутылку")
    if not drinks:
        st.warning("Сначала добавьте хотя бы один напиток.")
    else:
        drink_options = {f"{d['name']} ({d['category'] or 'Без категории'})": d['id'] for d in drinks}
        selected_drink = st.selectbox("Выберите напиток", options=list(drink_options.keys()))
        volume = st.number_input("Объем бутылки (мл)", min_value=100, value=750, step=50)
        remaining = st.number_input("Остаток (мл)", min_value=0, value=volume, step=10)

        if st.button("Добавить бутылку"):
            drink_id = drink_options[selected_drink]
            response = requests.post(f"{API_URL}/bottles", json={
                "drink_id": drink_id,
                "volume": volume,
                "remaining": remaining
            })
            if response.status_code == 200:
                st.success("Бутылка добавлена!")
                st.cache_data.clear()
                st.rerun()
            else:
                st.error("Ошибка добавления бутылки.")

# --- Вкладка 3: Сделать продажу ---
with tab3:
    st.subheader("Сделать продажу")
    if not bottles:
        st.warning("Сначала добавьте бутылки.")
    else:
        bottle_options = [
            f"{drink_map.get(b['drink_id'], 'Неизвестно')} ({b['remaining']:.0f} мл осталось)"
            for b in bottles if b['remaining'] > 0
        ]
        bottle_ids = [b['id'] for b in bottles if b['remaining'] > 0]

        if not bottle_options:
            st.warning("Нет бутылок с остатком.")
        else:
            selected_bottle = st.selectbox("Выберите бутылку", options=bottle_options)
            selected_bottle_id = bottle_ids[bottle_options.index(selected_bottle)]
            amount = st.number_input("Объем проданного (мл)", min_value=1, max_value=1000, value=50)

            if st.button("Зарегистрировать продажу"):
                if amount > 0:
                    response = requests.post(f"{API_URL}/sales", json={
                        "bottle_id": selected_bottle_id,
                        "amount": amount
                    })
                    if response.status_code == 200:
                        st.success(f"Продано {amount} мл из {selected_bottle.split(' (')[0]}!")
                        st.cache_data.clear()
                        st.rerun()
                    else:
                        st.error("Ошибка регистрации продажи.")
                else:
                    st.warning("Введите положительный объем.")

# --- Вкладка 4: Анализ ---
with tab4:
    st.subheader("📊 Анализ инвентаря")

    # Таблица продаж
    if sales:
        df = pd.DataFrame(sales)
        df['Напиток'] = df['bottle_id'].map(lambda x: drink_map.get(x, "Неизвестно"))
        df['Дата'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d %H:%M')
        df = df[['Дата', 'Напиток', 'amount']]
        df.columns = ['Дата', 'Напиток', 'Объем (мл)']
        st.dataframe(df, use_container_width=True)

        # Экспорт в CSV
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Скачать отчёт продаж (CSV)",
            data=csv,
            file_name="sales_report.csv",
            mime="text/csv"
        )

    # График: Остатки по бутылкам
    st.subheader("📉 Остатки по бутылкам")
    if bottles:
        remaining_df = pd.DataFrame([
            {
                "Напиток": drink_map.get(b["drink_id"], "Неизвестно"),
                "Остаток": b["remaining"],
                "Объём": b["volume"]
            } for b in bottles
        ])
        if not remaining_df.empty:
            fig = px.bar(
                remaining_df,
                x="Напиток",
                y="Остаток",
                title="Остатки в бутылках (мл)",
                color="Остаток",
                color_continuous_scale="Viridis",
                hover_data=["Объём"]
            )
            st.plotly_chart(fig, use_container_width=True)

    # График: Продажи по напиткам
    st.subheader("📈 Продажи по напиткам")
    if sales:
        sales_by_drink = df.groupby('Напиток')['Объем (мл)'].sum().reset_index()
        fig2 = px.pie(
            sales_by_drink,
            names='Напиток',
            values='Объем (мл)',
            title="Доля продаж по напиткам"
        )
        st.plotly_chart(fig2, use_container_width=True)

    # Общая статистика
    total_sold = sum(s['amount'] for s in sales) if sales else 0
    total_bottles = len(bottles)
    total_remaining = sum(b['remaining'] for b in bottles)
    st.info(f"📊 **Итого**: {total_sold:.0f} мл продано | {total_bottles} бутылок | {total_remaining:.0f} мл осталось")
