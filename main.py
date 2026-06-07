import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. MEMBUAT SIDEBAR MENU (Wajib di Atas!)
# ==========================================
menu = st.sidebar.selectbox(
    "Pilih Tugas:",
    [
        "No 1: Conditional State",
        "No 2: Dasar Pemrograman",
        "No 3: OOP Sederhana",
        "No 4: Visualisasi Grafik"
    ]
)

# ==========================================
# 2. LOGIKA PILIHAN MENU
# ==========================================

if menu == "No 1: Conditional State":
    st.title('Aplikasi Filter Data Mahasiswa')
    st.write('Contoh implementasi conditional state berdasarkan user input')
    
    # Menyiapkan data dummy
    data = {
        'Nama': ['kia', 'feli', 'nana', 'anun', 'dina'],
        'Usia': [85, 90, 55, 70, 65],
        'Kota': ['lulus', 'lulus', 'tidak lulus', 'lulus', 'tidak lulus']
    }
    df = pd.DataFrame(data)
    
    st.sidebar.header('Fitur Filter')
    pilihan_filter = st.sidebar.selectbox(
        'Pilih cara menampilkan data:',
        ['tampilkan semua data', 'berdasarkan status kelulusan', 'berdasarkan nilai minimum']
    )
    
    if pilihan_filter == 'tampilkan semua data':
        st.subheader('Menampilkan semua data')
        st.dataframe(df)
        
    elif pilihan_filter == 'berdasarkan status kelulusan':
        status_input = st.sidebar.radio('Pilih status kelulusan:', ['lulus', 'tidak lulus'])
        st.subheader(f'Menampilkan data mahasiswa dengan status = {status_input}')
        filtered_data = df[df['Kota'] == status_input]
        st.dataframe(filtered_data)
        
    elif pilihan_filter == 'berdasarkan nilai minimum':
        nilai_minimum = st.sidebar.slider('Pilih nilai minimum:', min_value=0, max_value=100, value=50)
        st.subheader(f'Menampilkan data mahasiswa dengan nilai >= {nilai_minimum}')
        # Sesuai data dummy di atas, kolom usiamu berisi angka (85, 90, dst), maka filter menggunakan 'Usia'
        filtered_data = df[df['Usia'] >= nilai_minimum]
        st.dataframe(filtered_data)


elif menu == "No 2: Dasar Pemrograman":
    st.header("Tugas 2: Tipe Data, Variabel, Typecasting, Operasi, & Array")
    st.subheader("1. Variabel, Tipe Data, & Typecasting")
    input_angka = st.text_input("Masukkan angka (berupa string teks):", "10")
    angka_int = int(input_angka)
    st.write(f"Hasil Typecasting ke Integer: {angka_int} (Tipe: `{type(angka_int).__name__}`)")


elif menu == "No 3: OOP Sederhana":
    st.header("Tugas 3: OOP Sederhana & Implementasi")
    
    class Kendaraan:
        def __init__(self, merk, jenis, kecepatan_maks):
            self.merk = merk
            self.jenis = jenis
            self.kecepatan_maks = kecepatan_maks
        def deskripsi(self):
            return f"Kendaraan ini adalah {self.jenis} bermerk {self.merk} dengan kecepatan maksimal {self.kecepatan_maks}"

    merk_input = st.text_input("Merk Kendaraan:", "Toyota")
    jenis_input = st.selectbox("Jenis Kendaraan:", ["Mobil", "Sepeda Motor", "Truk"])
    kecepatan_input = st.number_input("Kecepatan Maksimal (km/jam):", min_value=0, value=180)
    
    if st.button("Buat Objek OOP"):
        mobil_user = Kendaraan(merk_input, jenis_input, kecepatan_input)
        st.info(mobil_user.deskripsi())


elif menu == "No 4: Visualisasi Grafik":
    st.header("Tugas 4: Visualisasi Grafik")
    st.write("Menampilkan grafik penjualan produk bulanan.")
    
    bulan = ['Januari', 'Februari', 'Maret', 'April', 'Mei']
    n1 = st.number_input("Penjualan Januari:", value=50)
    n2 = st.number_input("Penjualan Februari:", value=60)
    n3 = st.number_input("Penjualan Maret:", value=45)
    n4 = st.number_input("Penjualan April:", value=75)
    n5 = st.number_input("Penjualan Mei:", value=80)
    
    if st.button("Tampilkan Grafik"):
        penjualan = [n1, n2, n3, n4, n5]
        fig, ax = plt.subplots()
        ax.bar(bulan, penjualan, color='skyblue')
        st.pyplot(fig)