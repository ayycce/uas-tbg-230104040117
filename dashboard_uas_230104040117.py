# =========================================================
# ⚡ SMART ENERGY CONSUMPTION ANALYTICS DASHBOARD
# UAS Big Data Technology
# =========================================================

import streamlit as st
from pyspark.sql import SparkSession
import plotly.express as px
import pandas as pd
from sklearn.linear_model import LinearRegression
import os

# =========================================================
# 1. PAGE CONFIGURATION & CUSTOM CSS
# =========================================================
st.set_page_config(
    page_title="Smart Energy Analytics",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main { background-color: #0E1117; color: white; }
    .stMetric {
        background: linear-gradient(135deg, #1f2937, #111827);
        padding: 18px;
        border-radius: 18px;
        border: 1px solid rgba(255,255,255,0.08);
        box-shadow: 0 4px 20px rgba(0,0,0,0.25);
    }
    h1, h2, h3 { color: white; }
</style>
""", unsafe_allow_html=True)

st.title("⚡ Smart Energy Consumption Analytics")
st.caption("Monitoring Kawasan Industri Berbasis IoT & Big Data (Spark + Machine Learning)")
st.markdown("---")

# =========================================================
# 2. INIT SPARK & LOAD DATA
# =========================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

@st.cache_resource
def get_spark():
    return SparkSession.builder.appName("UAS_Energy_Dashboard").getOrCreate()

spark = get_spark()

def load_parquet(folder_name):
    path = os.path.join(OUTPUT_DIR, folder_name)
    if not os.path.exists(path):
        st.error(f"⚠️ Dataset '{folder_name}' tidak ditemukan. Jalankan Engine Spark terlebih dahulu.")
        st.stop()
    return spark.read.parquet(path).toPandas()

try:
    df_total = load_parquet("energy_total")
    df_time = load_parquet("energy_time")
    df_ml = load_parquet("ml_energy")
except Exception as e:
    st.error(f"❌ Error memuat data: {e}")
    st.stop()

# =========================================================
# 3. SIDEBAR FILTER SEKTOR
# =========================================================
st.sidebar.title("⚙️ Control Panel")
sectors = df_total["sector"].unique()

selected_sec = st.sidebar.selectbox("📍 Pilih Sektor Kawasan", sectors)
filtered_total = df_total[df_total["sector"] == selected_sec]

st.sidebar.markdown("---")
st.sidebar.info("Dashboard ini memonitor penggunaan daya (kWh) secara real-time pada kawasan industri dan residensial.")

# =========================================================
# 4. KPI METRICS
# =========================================================
st.subheader("📊 Indikator Konsumsi Energi")

total_all = int(df_total["total_power"].sum())
selected_total = int(filtered_total["total_power"].sum())
highest_sector = df_total.groupby("sector")["total_power"].sum().idxmax()

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="🔌 Total Konsumsi (Semua Sektor)", value=f"{total_all:,} kWh")
with col2:
    st.metric(label=f"🏢 Total di {selected_sec}", value=f"{selected_total:,} kWh")
with col3:
    st.metric(label="🔥 Sektor Terboros", value=highest_sector)

st.markdown("---")

# =========================================================
# 5. VISUALIZATION & AI PREDICTION
# =========================================================
left_col, right_col = st.columns([1.3, 1])

with left_col:
    st.subheader("📈 Tren Konsumsi Energi (per 10 Menit)")
    
    # Ekstrak format waktu dari Spark
    df_time["waktu"] = df_time["window"].apply(lambda x: x[0] if isinstance(x, tuple) else x.start)
    
    fig = px.line(
        df_time, x="waktu", y="total_power", color="sector", 
        markers=True, template="plotly_dark",
        title="Distribusi Beban Listrik"
    )
    fig.update_layout(xaxis_title="Waktu", yaxis_title="Penggunaan Daya (kWh)", height=450)
    st.plotly_chart(fig, use_container_width=True)

with right_col:
    st.subheader("🤖 Prediksi Lonjakan Daya (AI)")
    
    # ML Linear Regression Training
    X = df_ml[["hour"]]
    y = df_ml["power_usage"]
    
    model = LinearRegression()
    model.fit(X, y)
    
    st.markdown("### ⏰ Simulasi Beban per Jam")
    jam_input = st.slider("Pilih Jam Operasional (0 - 23):", 0, 23, 12)
    
    prediksi = model.predict([[jam_input]])
    hasil = int(prediksi[0])
    
    st.success(f"🎯 Pada pukul **{jam_input}:00**, diprediksi rata-rata penggunaan daya listrik mencapai **{hasil} kWh** per sensor.")
    
    # Indikator Status
    if hasil >= 600:
        st.error("🔴 Status Beban Listrik: SANGAT TINGGI (Rawan Overload)")
    elif hasil >= 400:
        st.warning("🟡 Status Beban Listrik: SEDANG (Aman)")
    else:
        st.info("🟢 Status Beban Listrik: RENDAH (Efisien)")

st.markdown("---")
st.markdown("<div style='text-align: center; color: gray;'>UAS Big Data Technology 2026 • Smart Energy Analytics</div>", unsafe_allow_html=True)