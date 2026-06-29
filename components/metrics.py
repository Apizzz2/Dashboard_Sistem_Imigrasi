import streamlit as st


def kpi_card(value: str, label: str, color: str = "") -> str:
    """
    Kembalikan HTML satu KPI card.

    Args:
        value: Nilai utama yang ditampilkan (bisa berisi emoji)
        label: Label di bawah nilai
        color: Kelas warna tambahan — "green", "red", "yellow", "gold", atau "" (biru default)

    Returns:
        String HTML siap pakai untuk st.markdown()
    """
    cls = f"kpi-card {color}".strip()
    return f"""<div class="{cls}">
        <div class="kpi-val">{value}</div>
        <div class="kpi-label">{label}</div>
    </div>"""


def render_kpi_evaluasi(total: int, rata: float, pos: int, neg: int, status: str):
    """
    Render baris 5 KPI card untuk halaman Evaluasi Pelayanan.

    Args:
        total:  Jumlah total ulasan
        rata:   Rata-rata rating
        pos:    Jumlah ulasan positif
        neg:    Jumlah ulasan negatif
        status: Label status kepuasan (dari status_label())
    """
    k1, k2, k3, k4, k5 = st.columns(5)

    with k1:
        st.markdown(kpi_card(str(total), "Total Ulasan"), unsafe_allow_html=True)

    with k2:
        st.markdown(kpi_card(f"{rata:.2f} ⭐", "Rata-rata Rating", "gold"),
                    unsafe_allow_html=True)

    with k3:
        pct_pos = pos / total * 100 if total else 0
        st.markdown(
            kpi_card(
                f'{pos} <span style="font-size:0.9rem;font-weight:400;">({pct_pos:.0f}%)</span>',
                "Ulasan Positif",
                "green",
            ),
            unsafe_allow_html=True,
        )

    with k4:
        pct_neg = neg / total * 100 if total else 0
        st.markdown(
            kpi_card(
                f'{neg} <span style="font-size:0.9rem;font-weight:400;">({pct_neg:.0f}%)</span>',
                "Ulasan Negatif",
                "red",
            ),
            unsafe_allow_html=True,
        )

    with k5:
        st.markdown(
            kpi_card(
                f'<span style="font-size:1.1rem;">{status}</span>',
                "Status Kepuasan",
                "yellow",
            ),
            unsafe_allow_html=True,
        )


def render_kpi_pengaruh(rata: float, pos_pct: float, best_dim: str, worst_dim: str):
    """
    Render baris 4 KPI card untuk halaman Pengaruh Kualitas.

    Args:
        rata:      Rata-rata rating keseluruhan
        pos_pct:   Persentase ulasan positif
        best_dim:  Nama dimensi dengan rating tertinggi
        worst_dim: Nama dimensi dengan rating terendah
    """
    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(kpi_card(f"{rata:.2f} ⭐", "Rating Keseluruhan", "gold"),
                    unsafe_allow_html=True)

    with k2:
        st.markdown(kpi_card(f"{pos_pct:.0f}%", "Kepuasan Positif", "green"),
                    unsafe_allow_html=True)

    with k3:
        st.markdown(
            kpi_card(
                f'<span style="font-size:1rem;">{best_dim}</span>',
                "Dimensi Terbaik",
            ),
            unsafe_allow_html=True,
        )

    with k4:
        st.markdown(
            kpi_card(
                f'<span style="font-size:1rem;">{worst_dim}</span>',
                "Dimensi Terlemah",
                "red",
            ),
            unsafe_allow_html=True,
        )