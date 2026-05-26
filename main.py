import streamlit as st
import pandas as pd
import requests
import io
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- 頁面配置 (Cấu hình trang) ---
st.set_page_config(page_title="🏭 固定污染源排放量儀表板", layout="wide", page_icon="🏭")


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
        st.error(f"資料載入失敗 (Lỗi tải dữ liệu): {e}")
        return pd.DataFrame()


df = load_data()

if df.empty:
    st.warning("查無資料以供顯示 (Không có dữ liệu để hiển thị).")
    st.stop()

# --- 2. 主畫面與側邊欄 (Giao diện chính và Thanh bộ lọc) ---
st.title("🏭 固定污染源空氣污染物排放量分析")

# 側邊欄篩選器 (Thanh lọc dữ liệu bên trái)
all_areas = sorted(df['id_area'].dropna().unique())
selected_areas = st.sidebar.multiselect("選擇縣市區域:", all_areas, default=all_areas)
df_filtered = df[df['id_area'].isin(selected_areas)] if selected_areas else df

# Split Tabs (Chia Tabs hiển thị biểu đồ)
tab1, tab2, tab3 = st.tabs(["📊 前 10 大總排放量", "📈 TSP 綜合分析", "🍰 CO 排放結構對比"])

# --- TAB 1: 前 10 大總排放量 (Top 10 Tổng phát thải) ---
with tab1:
    st.subheader("🔝 總排放量最高的前十大公司")
    top_10 = df_filtered.groupby('comp_nam')['total_emissions'].sum().sort_values(ascending=False).head(
        10).reset_index()

    fig1 = px.bar(top_10, x='total_emissions', y='comp_nam', orientation='h',
                  labels={'total_emissions': '總排放量 (公噸)', 'comp_nam': '公司名稱'},
                  color='total_emissions', color_continuous_scale='Viridis')
    fig1.update_layout(yaxis={'categoryorder': 'total ascending'}, height=500)
    st.plotly_chart(fig1, use_container_width=True)

# --- TAB 2: TSP 綜合分析 (Biểu đồ trục kép TSP) ---
with tab2:
    st.subheader("🔝 前十大公司的總 TSP 排放量與平均防制效率")
    company_data = df_filtered.groupby('comp_nam').agg(
        total_tsp=('tsp_emi_value', 'sum'),
        avg_eff=('tsp_eff', 'mean')
    ).sort_values(by='total_tsp', ascending=False).head(10).reset_index()

    fig2 = make_subplots(specs=[[{"secondary_y": True}]])
    fig2.add_trace(go.Bar(x=company_data['comp_nam'], y=company_data['total_tsp'],
                          name="總 TSP 排放量", marker_color='#2ecc71'), secondary_y=False)
    fig2.add_trace(go.Scatter(x=company_data['comp_nam'], y=company_data['avg_eff'],
                              name="平均 TSP 防制效率 (%)", mode="lines+markers", line=dict(color="red", width=3)),
                   secondary_y=True)

    fig2.update_layout(hovermode="x unified", height=500, xaxis_tickangle=-45)
    fig2.update_yaxes(title_text="排放量 (公噸)", secondary_y=False)
    fig2.update_yaxes(title_text="防制效率 (%)", secondary_y=True, range=[0, 110])
    st.plotly_chart(fig2, use_container_width=True)

# --- TAB 3: CO 排放結構對比 (Biểu đồ tròn CO) ---
with tab3:
    st.subheader("📊 一氧化碳 (CO) 排放結構對比分析 (最大 vs 最小)")
    co_comp = df_filtered.groupby('comp_nam')['co_emi_value'].sum().sort_values(ascending=False)
    top_5_co = co_comp.head(5).reset_index()
    bottom_5_co = co_comp[co_comp > 0].tail(5).reset_index()

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**🟢 CO 排放量最大前 5 大廠商 (Top 5 Max)**")
        fig_pie1 = px.pie(top_5_co, values='co_emi_value', names='comp_nam', hole=0.3)
        st.plotly_chart(fig_pie1, use_container_width=True)
    with col2:
        st.markdown("**🟡 CO 排放量最小前 5 大廠商 (Top 5 Min > 0)**")
        fig_pie2 = px.pie(bottom_5_co, values='co_emi_value', names='comp_nam', hole=0.3)
        st.plotly_chart(fig_pie2, use_container_width=True)

# --- 3. 詳細資料表格 (Bảng dữ liệu chi tiết) ---
st.divider()
if st.checkbox("🔍 顯示當前篩選數據表 (詳細資料)"):
    st.dataframe(df_filtered, use_container_width=True)