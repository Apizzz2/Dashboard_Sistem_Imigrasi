import streamlit as st
import pandas as pd


def render_upload_zone():
    """
    Render zona upload CSV lengkap dengan visual, instruksi kolom,
    file uploader Streamlit, dan handling data.

    Jika upload berhasil, data disimpan ke st.session_state.data_ulasan
    dan halaman di-rerun otomatis.
    """
    st.markdown(
        """
        <div class="upload-zone">
            <span class="uz-visual">🌊</span>
            <span class="uz-wave">〰️〰️〰️</span>
            <h3>Upload Data Ulasan Masyarakat</h3>
            <p class="uz-sub">Mulai analisis kepuasan pelayanan dengan mengupload file CSV</p>
            <div class="uz-cols">
                <code>nama_reviewer</code>
                <code>rating</code>
                <code>ulasan</code>
                <code>waktu</code>
                <code>sentimen</code>
                <code>dimensi_servqual</code>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, col, _ = st.columns([1, 2, 1])
    with col:
        st.markdown(
            """
            <div style="background:rgba(13,33,68,0.6); border:1.5px solid rgba(86,160,224,0.35);
                        border-radius:12px; padding:0.8rem 1rem 0.5rem; margin-bottom:0.5rem;">
                <div style="color:#a8cef0; font-size:0.8rem; font-weight:600; margin-bottom:0.5rem;
                            letter-spacing:0.05em; text-transform:uppercase;">
                    📂 Pilih File CSV
                </div>
            """,
            unsafe_allow_html=True,
        )

        uploaded = st.file_uploader(
            "Pilih file CSV",
            type=["csv"],
            label_visibility="collapsed",
        )

        st.markdown("</div>", unsafe_allow_html=True)

        if uploaded:
            try:
                df_up = pd.read_csv(uploaded)
                df_up.columns = [
                    c.strip().lower().replace(" ", "_") for c in df_up.columns
                ]
                st.session_state.data_ulasan = df_up
                st.success(f"✅ {len(df_up)} ulasan berhasil dimuat!")
                st.rerun()
            except Exception as e:
                st.error(f"Gagal membaca file: {e}")


def render_info_strip(total: int, rata: float, pos: int, neg: int, net: int):
    """
    Render strip ringkasan data aktif di atas dashboard berdata.

    Args:
        total: Jumlah total ulasan
        rata:  Rata-rata rating
        pos:   Jumlah ulasan positif
        neg:   Jumlah ulasan negatif
        net:   Jumlah ulasan netral
    """
    st.markdown(
        f"""
        <div class="info-strip">
            <span class="is-lbl">✅ Data aktif:</span>
            <span class="is-val">{total} ulasan</span>
            <span class="is-sep">·</span>
            <span class="is-val">⭐ {rata:.2f}/5.0</span>
            <span class="is-sep">·</span>
            <span class="is-pos">▲ {pos} Positif</span>
            <span class="is-sep">·</span>
            <span class="is-neg">▼ {neg} Negatif</span>
            <span class="is-sep">·</span>
            <span class="is-val" style="color:#f39c12;">● {net} Netral</span>
        </div>
        """,
        unsafe_allow_html=True,
    )