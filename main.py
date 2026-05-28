import streamlit as st
import pandas as pd
import requests
import io
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from i18n import LANG_LABELS, t, translations


st.set_page_config(page_title=translations["page_title"]["zh_TW"], layout="wide", page_icon="🏭")

lang_code = st.sidebar.selectbox(
    "語言 / Language / Ngôn ngữ",
    list(LANG_LABELS.keys()),
    index=0,
    format_func=lambda code: LANG_LABELS[code]
)


# --- 1. 資料載入與處理 (Tải và xử lý dữ liệu) ---
@st.cache_data(ttl=3600)
def load_data():
    url = "https://data.moenv.gov.tw/api/v2/aqx_p_436?api_key=e75b1660-e564-4107-aad5-a8be1f905dd9&limit=1000&sort=ImportDate%20desc&format=CSV"
    try:
        response = requests.get(url, timeout=15)
        df = pd.read_csv(io.StringIO(response.text))

        emission_columns = [
            'tsp_emi_value', 'pm_emi_value', 'pm6_emi_value', 'pm25_emi_value',
            'co_emi_value', 'sox_emi_value', 'nox_emi_value', 'pb_emi_value', 'tsp_eff'
        ]
        for col in emission_columns:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

        # 計算總排放量 (Tính tổng phát thải giống Colab)
        df['total_emissions'] = df[['tsp_emi_value', 'pm_emi_value', 'pm6_emi_value', 'pm25_emi_value',
                                    'co_emi_value', 'sox_emi_value', 'nox_emi_value', 'pb_emi_value']].sum(axis=1)
        return df
    except Exception as e:
        st.error(t("load_error", lang_code).format(error=e))
        return pd.DataFrame()


df = load_data()

if df.empty:
    st.warning(t("warning_no_data", lang_code))
    st.stop()

# --- 2. 主畫面與側邊欄 (Giao diện chính và Thanh bộ lọc) ---
st.title(t("main_title", lang_code))

# 側邊欄篩選器 (Thanh lọc dữ liệu bên trái)
all_areas = sorted(df['id_area'].dropna().unique())
selected_areas = st.sidebar.multiselect(t("select_area_label", lang_code), all_areas, default=all_areas)
df_filtered = df[df['id_area'].isin(selected_areas)] if selected_areas else df

# Split Tabs (Chia Tabs hiển thị biểu đồ)
tab1, tab2, tab3 = st.tabs([
    t("tab_top10", lang_code),
    t("tab_tsp", lang_code),
    t("tab_co", lang_code)
])

# --- TAB 1: 前 10 大總排放量 (Top 10 Tổng phát thải) ---
with tab1:
    st.subheader(t("subheader_top10", lang_code))
    top_10 = df_filtered.groupby('comp_nam')['total_emissions'].sum().sort_values(ascending=False).head(
        10).reset_index()

    fig1 = px.bar(top_10, x='total_emissions', y='comp_nam', orientation='h',
                  labels={
                      'total_emissions': t("label_total_emissions", lang_code),
                      'comp_nam': t("label_company_name", lang_code)
                  },
                  color='total_emissions', color_continuous_scale='Viridis')
    fig1.update_layout(yaxis={'categoryorder': 'total ascending'}, height=500)
    st.plotly_chart(fig1, use_container_width=True)

# --- TAB 2: TSP 綜合分析 (Biểu đồ trục kép TSP) ---
with tab2:
    st.subheader(t("subheader_tsp", lang_code))
    company_data = df_filtered.groupby('comp_nam').agg(
        total_tsp=('tsp_emi_value', 'sum'),
        avg_eff=('tsp_eff', 'mean')
    ).sort_values(by='total_tsp', ascending=False).head(10).reset_index()

    fig2 = make_subplots(specs=[[{"secondary_y": True}]])
    fig2.add_trace(go.Bar(x=company_data['comp_nam'], y=company_data['total_tsp'],
                          name=t("bar_name_total_tsp", lang_code), marker_color='#2ecc71'), secondary_y=False)
    fig2.add_trace(go.Scatter(x=company_data['comp_nam'], y=company_data['avg_eff'],
                              name=t("line_name_avg_eff", lang_code), mode="lines+markers", line=dict(color="red", width=3)),
                   secondary_y=True)

    fig2.update_layout(hovermode="x unified", height=500, xaxis_tickangle=-45)
    fig2.update_yaxes(title_text=t("yaxis_emissions", lang_code), secondary_y=False)
    fig2.update_yaxes(title_text=t("yaxis_efficiency", lang_code), secondary_y=True, range=[0, 110])
    st.plotly_chart(fig2, use_container_width=True)

# --- TAB 3: CO 排放結構對比 (Biểu đồ tròn CO) ---
with tab3:
    st.subheader(t("subheader_co", lang_code))
    co_comp = df_filtered.groupby('comp_nam')['co_emi_value'].sum().sort_values(ascending=False)
    top_5_co = co_comp.head(5).reset_index()
    bottom_5_co = co_comp[co_comp > 0].tail(5).reset_index()

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(t("pie_max_title", lang_code))
        fig_pie1 = px.pie(top_5_co, values='co_emi_value', names='comp_nam', hole=0.3)
        st.plotly_chart(fig_pie1, use_container_width=True)
    with col2:
        st.markdown(t("pie_min_title", lang_code))
        fig_pie2 = px.pie(bottom_5_co, values='co_emi_value', names='comp_nam', hole=0.3)
        st.plotly_chart(fig_pie2, use_container_width=True)

# --- 3. 詳細資料表格 (Bảng dữ liệu chi tiết) ---
st.divider()
if st.checkbox(t("checkbox_show_table", lang_code)):
    st.dataframe(df_filtered, use_container_width=True)