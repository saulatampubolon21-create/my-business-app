import streamlit as st
import pandas as pd

# Judul Aplikasi
st.title("🚀 Aplikasi Bisnis Sampinganku")
st.subheader("Kelola keuntungan e-commerce tanpa spreadsheet manual")

# Input Data
with st.sidebar:
    st.header("Input Penjualan")
    nama_produk = st.text_input("Nama Produk")
    modal = st.number_input("Modal per item (Rp)", min_value=0)
    harga_jual = st.number_input("Harga Jual (Rp)", min_value=0)
    
    if st.button("Simpan Data"):
        st.success(f"Data {nama_produk} Berhasil Dicatat!")

# Dashboard Sederhana (Visualisasi)
col1, col2 = st.columns(2)
with col1:
    st.metric("Total Omzet", "Rp 0", "0%")
with col2:
    st.metric("Untung Bersih", "Rp 0", "0%")

st.info("Catatan: Karena ini versi demo di browser, data akan hilang jika halaman di-refresh. Untuk menyimpan permanen, kita butuh koneksi ke GitHub nanti.")
