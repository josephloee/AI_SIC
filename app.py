import streamlit as st
from transformers import pipeline

# =============================
# LOAD MODEL SENTIMENT
# =============================
sentiment_model = pipeline("sentiment-analysis")

# =============================
# FUNGSI KLASIFIKASI KATEGORI
# =============================
def klasifikasi_keluhan(teks):
    teks = teks.lower()
    kategori = []

    if "antri" in teks or "lama" in teks or "menunggu" in teks:
        kategori.append("Waktu Antrian")

    if "dokter" in teks:
        kategori.append("Pelayanan Dokter")

    if "perawat" in teks:
        kategori.append("Pelayanan Perawat")

    if "ruang" in teks or "fasilitas" in teks or "toilet" in teks:
        kategori.append("Fasilitas")

    if "pendaftaran" in teks or "administrasi" in teks:
        kategori.append("Administrasi")

    if not kategori:
        kategori.append("Umum")

    return kategori

# =============================
# FUNGSI REKOMENDASI
# =============================
def rekomendasi_layanan(kategori):
    rekomendasi = []

    for k in kategori:
        if k == "Waktu Antrian":
            rekomendasi.append("Evaluasi dan optimalkan sistem antrian")
        elif k == "Pelayanan Dokter":
            rekomendasi.append("Penyesuaian jadwal dan peningkatan komunikasi dokter")
        elif k == "Pelayanan Perawat":
            rekomendasi.append("Pelatihan pelayanan dan etika perawat")
        elif k == "Fasilitas":
            rekomendasi.append("Perbaikan dan peningkatan fasilitas rumah sakit")
        elif k == "Administrasi":
            rekomendasi.append("Penyederhanaan proses administrasi")
        else:
            rekomendasi.append("Evaluasi pelayanan secara umum")

    return rekomendasi

# =============================
# STREAMLIT UI
# =============================
st.title("Sistem Informasi Cerdas Rumah Sakit")
st.write("Analisis Sentimen, Klasifikasi Keluhan, dan Rekomendasi Layanan")

ulasan = st.text_area("Masukkan ulasan pasien:")

if st.button("Proses"):
    if ulasan.strip() != "":
        # Sentiment Analysis
        hasil_sentimen = sentiment_model(ulasan)
        sentimen = hasil_sentimen[0]["label"]
        skor = hasil_sentimen[0]["score"]

        # Klasifikasi
        kategori = klasifikasi_keluhan(ulasan)

        # Rekomendasi
        rekom = rekomendasi_layanan(kategori)

        # OUTPUT
        st.subheader("Hasil Analisis")
        st.write(f"**Sentimen:** {sentimen}")
        st.write(f"**Confidence:** {skor:.2f}")

        st.subheader("Kategori Keluhan")
        for k in kategori:
            st.write(f"- {k}")

        st.subheader("Rekomendasi Layanan")
        for r in rekom:
            st.write(f"- {r}")

    else:
        st.warning("Ulasan tidak boleh kosong")
