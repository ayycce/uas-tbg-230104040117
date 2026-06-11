# ==========================================
# UAS BIG DATA - SMART ENERGY ENGINE
# ==========================================
import os
import shutil
import random
from datetime import datetime, timedelta
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, window, sum as _sum, hour

# 1. Konfigurasi Path Absolute (Wajib UAS)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# 2. Inisialisasi Spark
spark = SparkSession.builder \
    .appName("UAS_SmartEnergy_Aisyah") \
    .config("spark.sql.parquet.compression.codec", "snappy") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
print("🚀 Spark Ready! Memulai Pemrosesan Data Sensor Energi...")

# 3. Bersihkan folder output lama agar tidak tumpang tindih
if os.path.exists(OUTPUT_DIR):
    shutil.rmtree(OUTPUT_DIR)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 4. Generate Data Simulasi (150 menit, random 100-1000 kWh)
sectors = ["Industrial_A", "Industrial_B", "Residential_C"]
start_time = datetime(2026, 6, 11, 7, 0) # Simulasi mulai jam 07:00 pagi
energy_data = []

for i in range(150):
    for sec in sectors:
        energy_data.append((
            start_time + timedelta(minutes=i),
            sec,
            random.randint(100, 1000)
        ))

# Buat DataFrame
df = spark.createDataFrame(energy_data, ["timestamp", "sector", "power_usage"])

# 5. Spark Processing
# a. Total konsumsi energi per sektor
total_df = df.groupBy("sector").agg(_sum("power_usage").alias("total_power"))

# b. Agregasi konsumsi tiap 10 menit
time_df = df.groupBy(
    window(col("timestamp"), "10 minutes"),
    "sector"
).agg(_sum("power_usage").alias("total_power"))

# c. Dataset AI berdasarkan hour
ml_df = df.withColumn("hour", hour(col("timestamp")))

# 6. Simpan ke Parquet (Format Folder Wajib UAS)
def save_data(dataframe, folder_name):
    try:
        path = os.path.join(OUTPUT_DIR, folder_name)
        print(f"💾 Menyimpan data ke: {path} ...")
        dataframe.write.mode("overwrite").parquet(path)
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")

save_data(total_df, "energy_total")
save_data(time_df, "energy_time")
save_data(ml_df, "ml_energy")

print("\n✅ SEMUA DATA UAS BERHASIL DISIMPAN!")
spark.stop()