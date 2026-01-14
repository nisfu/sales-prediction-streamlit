# Sales Prediction Dashboard
Aplikasi prediksi penjualan retail menggunakan Python dan Streamlit.

## 📌 Project Overview
Proyek ini bertujuan untuk mentransformasi data mentah dari sektor retail menjadi wawasan yang dapat ditindaklanjuti. Saya membangun model **Machine Learning** untuk memprediksi volume penjualan produk berdasarkan karakteristik barang dan lokasi toko. Hasil akhir dari proyek ini adalah sebuah **Interactive Web Dashboard** yang dapat digunakan oleh manajer toko untuk pengambilan keputusan stok barang.

## 🛠️ Tech Stack & Tools
* **Language:** Python
* **Libraries:** Pandas (Data Wrangling), Scikit-Learn (Modeling), Plotly (Visualization)
* **Interface:** Streamlit (Web Deployment)
* **Environment:** VS Code

## 📊 Key Workflow
1. **Data Cleaning:** Menangani 1.400+ missing values pada kolom berat produk dan melakukan standarisasi label pada kategori lemak produk.
2. **Exploratory Data Analysis (EDA):** Menganalisis korelasi antara visibilitas produk dan rating toko terhadap total penjualan.
3. **Predictive Modeling:** Mengimplementasikan algoritma **Linear Regression** untuk memprediksi angka penjualan secara objektif.
4. **Deployment:** Membangun aplikasi web interaktif agar model dapat diakses dengan mudah oleh pengguna non-teknis.

## 📈 Business Insights
* **Top Category:** Produk dalam kategori *Fruits and Vegetables* merupakan penyumbang pendapatan terbesar.
* **Optimization:** Stok barang harus disesuaikan dengan visibilitas produk di rak, karena terdapat korelasi positif antara penempatan produk strategis dengan volume penjualan.

## 🚀 How to Use the App
1. Clone repository ini.
2. Pastikan library sudah terinstall: `pip install pandas scikit-learn streamlit plotly`.
3. Jalankan aplikasi melalui terminal: 
   ```bash
   streamlit run app_sales.py
