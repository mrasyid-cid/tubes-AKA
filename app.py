import streamlit as st
import time
import matplotlib.pyplot as plt
import sys
import gc

gc.disable()
sys.setrecursionlimit(20000)

st.set_page_config(page_title="Analisis Algoritma Segitiga", layout="wide")

st.title("🔺 Perbandingan Algoritma Segitiga Bintang")
st.markdown("**Rekursif vs Iteratif**")

# Fungsi-fungsi algoritma
def segitiga_rekursif(n, i=1):
    if i > n:
        return
    _ = " " * (n - i) + "*" * (2 * i - 1)
    segitiga_rekursif(n, i + 1)

def segitiga_iteratif(n):
    for i in range(1, n + 1):
        _ = " " * (n - i) + "*" * (2 * i - 1)

def hitung_waktu_rekursif(n):
    start = time.perf_counter()
    segitiga_rekursif(n)
    end = time.perf_counter()
    return end - start

def hitung_waktu_iteratif(n):
    start = time.perf_counter()
    segitiga_iteratif(n)
    end = time.perf_counter()
    return end - start

def print_hasil(n):
    hasil = []
    for i in range(1, n + 1):
        spasi = n - i
        bintang = 2 * i - 1
        hasil.append(" " * spasi + "*" * bintang)
    return "\n".join(hasil)

def ukur_waktu(func, n, repeat=100):
    total = 0
    for _ in range(repeat):
        start = time.perf_counter()
        func(n)
        end = time.perf_counter()
        total += end - start
    return total / repeat

# Sidebar untuk input
st.sidebar.header("⚙️ Pengaturan")
n = st.sidebar.number_input(
    "Masukkan nilai n (ukuran segitiga):",
    min_value=1,
    max_value=10000,
    value=50,
    step=1
)

st.sidebar.markdown("---")
show_triangle = st.sidebar.checkbox("Tampilkan bentuk segitiga", value=True)
show_comparison = st.sidebar.checkbox("Tampilkan perbandingan grafik", value=True)

# Tab layout
tab1, tab2, tab3 = st.tabs(["📊 Analisis Waktu", "🔺 Visualisasi Segitiga", "📈 Perbandingan Grafik"])

# Tab 1: Analisis Waktu
with tab1:
    st.header(f"Analisis Running Time untuk n = {n}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("⚙️ Algoritma Rekursif")
        with st.spinner("Menghitung waktu rekursif..."):
            waktu_rekursif = hitung_waktu_rekursif(n)
        st.metric("Running Time", f"{waktu_rekursif:.8f} detik")
    
    with col2:
        st.subheader("🔄 Algoritma Iteratif")
        with st.spinner("Menghitung waktu iteratif..."):
            waktu_iteratif = hitung_waktu_iteratif(n)
        st.metric("Running Time", f"{waktu_iteratif:.8f} detik")
    
    # Perbandingan
    st.markdown("---")
    if waktu_rekursif < waktu_iteratif:
        selisih = waktu_iteratif - waktu_rekursif
        persentase = (selisih / waktu_iteratif) * 100
        st.success(f"✅ Algoritma **Rekursif** lebih cepat {selisih:.8f} detik ({persentase:.2f}% lebih cepat)")
    else:
        selisih = waktu_rekursif - waktu_iteratif
        persentase = (selisih / waktu_rekursif) * 100
        st.success(f"✅ Algoritma **Iteratif** lebih cepat {selisih:.8f} detik ({persentase:.2f}% lebih cepat)")

# Tab 2: Visualisasi Segitiga
with tab2:
    st.header(f"Bentuk Segitiga Bintang (n = {n})")
    
    if show_triangle:
        if n <= 100:
            hasil_segitiga = print_hasil(n)
            st.code(hasil_segitiga, language=None)
        else:
            st.warning(f"⚠️ Nilai n terlalu besar ({n}) untuk ditampilkan. Menampilkan preview 50 baris pertama...")
            hasil_segitiga = print_hasil(50)
            st.code(hasil_segitiga, language=None)
    else:
        st.info("Aktifkan 'Tampilkan bentuk segitiga' di sidebar untuk melihat visualisasi")

# Tab 3: Perbandingan Grafik
with tab3:
    st.header("Perbandingan Running Time pada Berbagai Nilai n")
    
    if show_comparison:
        with st.spinner("Sedang mengukur performa untuk berbagai nilai n..."):
            n_values = [1, 10, 20, 50, 100, 250, 500, 750, 1000, 2000, 5000, 10000]
            
            waktu_rekursif_list = []
            waktu_iteratif_list = []
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for idx, n_val in enumerate(n_values):
                status_text.text(f"Mengukur n = {n_val}...")
                waktu_rekursif_list.append(ukur_waktu(segitiga_rekursif, n_val))
                waktu_iteratif_list.append(ukur_waktu(segitiga_iteratif, n_val))
                progress_bar.progress((idx + 1) / len(n_values))
            
            status_text.text("Selesai!")
            
            # Plotting
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.plot(n_values, waktu_rekursif_list, marker='o', label='Rekursif', linewidth=2)
            ax.plot(n_values, waktu_iteratif_list, marker='s', label='Iteratif', linewidth=2)
            ax.set_xlabel("Ukuran Input (n)", fontsize=12)
            ax.set_ylabel("Running Time (detik)", fontsize=12)
            ax.set_title("Perbandingan Running Time Rekursif vs Iteratif\nAlgoritma Segitiga Bintang", fontsize=14, fontweight='bold')
            ax.legend(fontsize=11)
            ax.grid(True, alpha=0.3)
            
            st.pyplot(fig)
            
            # Tabel data
            st.subheader("📋 Data Running Time")
            import pandas as pd
            df = pd.DataFrame({
                'n': n_values,
                'Rekursif (detik)': [f"{t:.8f}" for t in waktu_rekursif_list],
                'Iteratif (detik)': [f"{t:.8f}" for t in waktu_iteratif_list]
            })
            st.dataframe(df, use_container_width=True)
    else:
        st.info("Aktifkan 'Tampilkan perbandingan grafik' di sidebar untuk melihat analisis lengkap")

# Footer
st.markdown("---")
st.markdown("**💡 Catatan:** Algoritma iteratif umumnya lebih efisien untuk kasus sederhana karena tidak memiliki overhead pemanggilan fungsi rekursif.")