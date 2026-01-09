import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="도시 인구 대시보드",
    layout="wide",                   
    page_icon="🏙️"
)

st.title("🏙️ 대한민국 도시 인구 대시보드")
st.write("Step 3: 사이드바 필터로 데이터를 줄여봅니다.")
df = pd.read_csv("data/population.csv")

st.sidebar.header("🔎 필터")
years = sorted(df["연도"].unique())
cities = sorted(df["도시"].unique())

selected_year = st.sidebar.selectbox(
    "연도 선택",
    years
)
selected_cities = st.sidebar.multiselect(
    "도시 선택",
    cities,
    default=cities
)

filtered = df[
    (df["연도"] == selected_year) &
    (df["도시"].isin(selected_cities))
]

st.subheader("🎯 필터 결과")
st.caption(
    f"현재 선택: 연도={selected_year}, 도시={len(selected_cities)}개"
)

st.dataframe(filtered, use_container_width=True)