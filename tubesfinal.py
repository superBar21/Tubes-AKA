import streamlit as st
import time
import sys
import matplotlib.pyplot as plt
import pandas as pd



st.set_page_config(page_title="Analisis Algoritma", layout="centered")
if "raw_data" not in st.session_state:
    st.session_state.raw_data = []


sys.setrecursionlimit(3000)

def aritmatika_iteratif(n, a, b):
    total = 0
    current = a
    for i in range(n):
        total += current
        current += b
    return total

def aritmatika_rekursif(n, a, b):
    if n <= 0: return 0
    if n == 1: return a
    suku_n = a + (n - 1) * b
    return suku_n + aritmatika_rekursif(n - 1, a, b)

st.title("💼 Analisis Kenaikan Gaji Tahunan")
st.write(
    "Aplikasi ini menghitung **total gaji karyawan selama beberapa tahun** "
    "dengan kenaikan gaji tahunan tetap, serta membandingkan "
    "efisiensi algoritma iteratif dan rekursif.")


n = st.number_input(
    "Lama Kerja (dalam tahun)", 
    min_value=1, 
    max_value=2000, 
    value=10
)

a = st.number_input(
    "Gaji Awal (Tahun Pertama)", 
    value=1_000_000,
    step=100_000
)

b = st.number_input(
    "Kenaikan Gaji Tahunan", 
    value=500_000,
    step=50_000
)


if st.button("Hitung Total Gaji"):

    start_it = time.perf_counter()
    res_it = aritmatika_iteratif(n, a, b)
    time_it = (time.perf_counter() - start_it) * 1000

    try:
        start_rec = time.perf_counter()
        res_rec = aritmatika_rekursif(n, a, b)
        time_rec = (time.perf_counter() - start_rec) * 1000
    except RecursionError:
        time_rec = "Limit Tercapai"
        res_rec = "N/A"
        
    st.session_state.raw_data.append({
        "n": n,
        "a": a,
        "b": b,
        "waktu_iteratif_ms": time_it,
        "waktu_rekursif_ms": time_rec,
        "hasil_iteratif": res_it,
        "hasil_rekursif": res_rec
    })

    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Waktu Iteratif", f"{time_it:.6f} ms")
        st.info(f"Total Gaji (Iteratif): Rp{res_it:,}")

    with col2:
        if isinstance(time_rec, float):
            st.metric("Waktu Rekursif", f"{time_rec:.6f} ms")
            st.success(f"Total Gaji (Rekursif): Rp{res_rec:,}")
        else:
            st.error("Rekursif Gagal (Stack Overflow)")

    st.write("---")
    st.subheader("📈 Grafik Pertumbuhan Waktu Eksekusi")
    st.caption(
    "Grafik menunjukkan perbandingan waktu eksekusi algoritma iteratif "
    "dan rekursif dalam menghitung **total gaji karyawan** "
    "seiring bertambahnya lama kerja (tahun)."
    )

    
    chart_placeholder = st.empty()
    chart_data = []
    
    range_n = list(range(1, n + 1))

    progress_bar = st.progress(0)
    
    for i, test_n in enumerate(range_n):
        t0 = time.perf_counter()
        aritmatika_iteratif(test_n, a, b)
        dur_it = (time.perf_counter() - t0) * 1000
    
        try:
            t0 = time.perf_counter()
            aritmatika_rekursif(test_n, a, b)
            dur_rec = (time.perf_counter() - t0) * 1000
        except RecursionError:
            dur_rec = None

        chart_data.append({
            "n": test_n,
            "Iteratif": dur_it,
            "Rekursif": dur_rec
        })
        
        chart_placeholder.line_chart(
            chart_data, 
            x="n", 
            y=["Iteratif", "Rekursif"], 
            color=["#00ff00", "#ff0000"] 
        )
        
        progress_bar.progress((i + 1) / len(range_n))

    st.markdown("""
        <div style="display: flex; gap: 20px; justify-content: center; margin-top: 10px;">
            <span style="color: #00ff00; font-weight: bold;">● Iteratif (Hijau)</span>
            <span style="color: #ff0000; font-weight: bold;">● Rekursif (Merah)</span>
        </div>
    """, unsafe_allow_html=True)
