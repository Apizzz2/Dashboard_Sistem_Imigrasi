import streamlit as st


def render_menu_cards(go_to_fn):
    """
    Render tiga card navigasi utama dashboard:
    - Evaluasi Pelayanan
    - Pengaruh Kualitas
    - Ganti Data (Reset)

    Tombol HTML dan JavaScript onclick dihapus sepenuhnya.
    Setiap card menggunakan st.button() Streamlit asli.

    Args:
        go_to_fn: Fungsi navigasi go_to() dari utils.helper
    """

    st.markdown(
        """
        <div class="menu-grid">
            <div class="mcard">
                <div class="mcard-top">
                    <div class="mcard-icon">📋</div>
                    <div class="mcard-title">Evaluasi Pelayanan</div>
                    <div class="mcard-desc">Distribusi rating, tren waktu, performa tiap dimensi
                    SERVQUAL, dan rekomendasi perbaikan otomatis</div>
                </div>
            </div>
            <div class="mcard">
                <div class="mcard-top">
                    <div class="mcard-icon">📈</div>
                    <div class="mcard-title">Pengaruh Kualitas</div>
                    <div class="mcard-desc">Radar SERVQUAL, gap analysis harapan vs realisasi,
                    heatmap sentimen, dan tren per bulan</div>
                </div>
            </div>
            <div class="mcard mcard-danger">
                <div class="mcard-top">
                    <div class="mcard-icon">🗑️</div>
                    <div class="mcard-title">Ganti Data</div>
                    <div class="mcard-desc">Hapus data saat ini dan upload ulang file CSV
                    ulasan yang baru</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📋  Buka Evaluasi", key="btn_eval", use_container_width=True):
            go_to_fn("evaluasi")

    with col2:
        if st.button("📈  Buka Pengaruh", key="btn_pen", use_container_width=True):
            go_to_fn("pengaruh")

    with col3:
        if st.button("🗑️  Reset Data", key="btn_reset", use_container_width=True):
            st.session_state.data_ulasan = __import__("pandas").DataFrame()
            st.rerun()