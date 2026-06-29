import streamlit as st


# ============================================================
# NAVIGASI
# ============================================================

def go_to(page: str):
    """
    Navigasi ke halaman tertentu dengan mengubah session_state.page
    dan memanggil st.rerun().

    Args:
        page: Nama halaman tujuan — 'welcome', 'dashboard', 'evaluasi', 'pengaruh'
    """
    st.session_state.page = page
    st.rerun()


def init_session_state():
    """
    Inisialisasi session state default saat aplikasi pertama kali dijalankan.
    Dipanggil sekali di awal app.py.
    """
    import pandas as pd

    if "page" not in st.session_state:
        st.session_state.page = "welcome"
    if "data_ulasan" not in st.session_state:
        st.session_state.data_ulasan = pd.DataFrame()


# ============================================================
# PLOTLY THEME
# ============================================================

PBASE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#a8cef0", family="Inter", size=11),
    title_font=dict(color="#f0f8ff", size=13, family="Inter"),
    legend=dict(
        bgcolor="rgba(13,33,68,0.6)",
        bordercolor="rgba(86,160,224,0.25)",
        borderwidth=1,
        font=dict(color="#a8cef0", size=11),
    ),
    margin=dict(l=8, r=8, t=38, b=8),
    xaxis=dict(
        gridcolor="rgba(86,160,224,0.08)",
        linecolor="rgba(86,160,224,0.15)",
        tickfont=dict(color="#a8cef0", size=10),
        title_font=dict(color="#a8cef0"),
    ),
    yaxis=dict(
        gridcolor="rgba(86,160,224,0.08)",
        linecolor="rgba(86,160,224,0.15)",
        tickfont=dict(color="#a8cef0", size=10),
        title_font=dict(color="#a8cef0"),
    ),
    hoverlabel=dict(
        bgcolor="#0d2144",
        bordercolor="rgba(86,160,224,0.4)",
        font=dict(color="#f0f8ff", size=12),
    ),
)


def pt(fig):
    """
    Terapkan PBASE theme ke figure Plotly.

    Args:
        fig: Figure Plotly

    Returns:
        Figure yang sama setelah update_layout dengan PBASE
    """
    fig.update_layout(**PBASE)
    return fig


# ============================================================
# LABEL & STATUS
# ============================================================

def status_label(rata: float) -> str:
    """
    Kembalikan label status kepuasan berdasarkan rata-rata rating.

    Args:
        rata: Rata-rata rating (float, skala 1–5)

    Returns:
        String label dengan emoji
    """
    if rata >= 4.5:
        return "Sangat Puas 🌟"
    elif rata >= 3.5:
        return "Puas ✅"
    elif rata >= 2.5:
        return "Cukup ⚠️"
    else:
        return "Perlu Perbaikan ❌"


def tingkat_kepuasan(rata: float) -> str:
    """
    Kembalikan label tingkat kepuasan singkat untuk insight korelasi.

    Args:
        rata: Rata-rata rating (float, skala 1–5)

    Returns:
        String label dengan indikator warna emoji
    """
    if rata >= 4:
        return "Baik 🟢"
    elif rata >= 3:
        return "Cukup 🟡"
    else:
        return "Perlu Perhatian 🔴"


# ============================================================
# REKOMENDASI
# ============================================================

REKOM = {
    "Tangible": [
        "Perbaiki fasilitas fisik dan kenyamanan ruang tunggu",
        "Tambah kapasitas tempat duduk dan perbaiki AC",
        "Tingkatkan kebersihan toilet dan area pelayanan",
    ],
    "Reliability": [
        "Evaluasi standar waktu penyelesaian dokumen paspor",
        "Tingkatkan konsistensi SOP di semua loket",
        "Pastikan informasi persyaratan selalu akurat dan terbaru",
    ],
    "Responsiveness": [
        "Tingkatkan kecepatan respons petugas terhadap pertanyaan",
        "Implementasi sistem antrian online untuk mengurangi penumpukan",
        "Tambah loket pelayanan di jam-jam sibuk",
    ],
    "Assurance": [
        "Perkuat pelatihan kompetensi dan komunikasi petugas",
        "Pertahankan kesopanan dan keramahan dalam setiap interaksi",
        "Tingkatkan transparansi informasi proses pengurusan dokumen",
    ],
    "Empathy": [
        "Latih petugas lebih proaktif membantu pemohon yang bingung",
        "Sediakan petugas khusus (customer service) di area depan",
        "Tingkatkan perhatian personal, terutama untuk lansia dan disabilitas",
    ],
}


def get_rekom(dimensi: str) -> list:
    """
    Ambil daftar rekomendasi untuk dimensi SERVQUAL tertentu.

    Args:
        dimensi: Nama dimensi, contoh 'Tangible', 'Reliability', dll.

    Returns:
        List string rekomendasi, atau list kosong jika dimensi tidak ditemukan
    """
    return REKOM.get(dimensi, [])