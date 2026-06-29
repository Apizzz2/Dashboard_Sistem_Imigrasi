import streamlit as st


def render_welcome(go_to_fn):
    """
    Render halaman welcome lengkap dengan hero section, stat tiles,
    method pills, dan tombol masuk ke dashboard.

    Args:
        go_to_fn: Fungsi navigasi go_to() dari utils.helper
    """
    st.markdown(
        """
        <div class="welcome-wrap">
            <div class="orb-1"></div>
            <div class="orb-2"></div>
            <div class="badge">🛂 &nbsp; Sistem Informasi Keimigrasian</div>
            <div class="welcome-title">
                Analisis Kepuasan<br>
                <span class="accent">Pelayanan Imigrasi</span>
            </div>
            <div class="divider-line"></div>
            <div class="welcome-sub">Kantor Imigrasi Kelas II TPI Langsa</div>
            <div class="welcome-org">Berbasis Ulasan Masyarakat &nbsp;·&nbsp; Metode SERVQUAL</div>
            <div class="stat-grid">
                <div class="stat-tile">
                    <span class="st-num">5</span>
                    <span class="st-lbl">Dimensi SERVQUAL</span>
                </div>
                <div class="stat-tile">
                    <span class="st-num">2</span>
                    <span class="st-lbl">Modul Analisis</span>
                </div>
                <div class="stat-tile">
                    <span class="st-num">🌊</span>
                    <span class="st-lbl">Berbasis Data</span>
                </div>
            </div>
            <div class="method-pills">
                <span class="pill">📋 Evaluasi Pelayanan</span>
                <span class="pill">📈 Pengaruh Kualitas</span>
                <span class="pill">🔍 Gap Analysis</span>
                <span class="pill">📊 Radar SERVQUAL</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, col, _ = st.columns([1, 1, 1])
    with col:
        st.markdown(
            "<div style='margin-top:-3.5rem; position:relative; z-index:10;'>",
            unsafe_allow_html=True,
        )
        if st.button("🚀  Masuk ke Dashboard", use_container_width=True):
            go_to_fn("dashboard")
        st.markdown(
            """
            <div style='text-align:center; margin-top:0.8rem; font-size:0.75rem;
                        color:rgba(168,206,240,0.5);'>
                Universitas Samudra · Teknik Informatika
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)