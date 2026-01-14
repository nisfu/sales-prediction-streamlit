import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# 1. JUDUL APLIKASI
st.set_page_config(page_title="Sales Predictor", layout="centered")
st.title("📊 Smart Sales Predictor")
st.markdown("Aplikasi ini menggunakan **Machine Learning** untuk memprediksi penjualan berdasarkan kriteria produk.")

# 2. LOAD & PREPARE DATA (OTAK AI)
@st.cache_data # Supaya aplikasi cepat, data hanya dibaca sekali
def load_and_train():
    # Pastikan nama file sesuai dengan file CSV kamu
    df = pd.read_excel('data_toko.xlsx') 
    df['Item Weight'] = df['Item Weight'].fillna(df['Item Weight'].mean())
    
    X = df[['Item Weight', 'Item Visibility', 'Rating']]
    y = df['Sales']
    
    model = LinearRegression()
    model.fit(X, y)
    return model

model = load_and_train()

# 3. SIDEBAR / INPUT FORM (TUBUH)
st.sidebar.header("Input Detail Produk")
berat = st.sidebar.number_input("Berat Barang (kg)", 4.0, 30.0, 12.0)
visibilitas = st.sidebar.slider("Visibilitas (0.0 - 0.3)", 0.0, 0.3, 0.06, format="%.2f")
rating = st.sidebar.slider("Rating Pelanggan", 1.0, 5.0, 4.0)

# 4. EKSEKUSI PREDIKSI
if st.sidebar.button("Prediksi Sekarang"):
    # Membuat data baru dari inputan user
    data_input = pd.DataFrame({
        'Item Weight': [berat],
        'Item Visibility': [visibilitas],
        'Rating': [rating]
    })
    
    prediksi = model.predict(data_input)
    
    # Menampilkan Hasil
    st.balloons() # Efek perayaan
    st.subheader("Hasil Prediksi:")
    st.metric(label="Estimasi Penjualan", value=f"{prediksi[0]:.2f} Unit")
    st.write(f"Berdasarkan data, produk dengan berat {berat}kg dan rating {rating} diperkirakan akan terjual sebanyak {prediksi[0]:.2f} unit.")
else:
    st.info("Silakan atur parameter di samping kiri dan klik tombol Prediksi.")

#grafik di bawah hasil prediksi agar user bisa melihat tren datanya
st.divider()
st.subheader("Lihat Tren Penjualan")
# Menampilkan grafik yang tadi kita buat di Level 1 & 2
df_yearly = pd.read_excel('data_toko.xlsx').groupby('Outlet Establishment Year')['Sales'].sum().reset_index()
st.line_chart(data=df_yearly, x='Outlet Establishment Year', y='Sales')