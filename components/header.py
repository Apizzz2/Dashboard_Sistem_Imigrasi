import streamlit as st


def topbar(icon: str, title: str, subtitle: str, back_label: str, back_page: str):
    """
    Render topbar navigasi dengan tombol kembali.

    Args:
        icon:       Emoji/ikon di kiri
        title:      Judul halaman
        subtitle:   Subjudul / keterangan
        back_label: Label tombol kembali, contoh "← Dashboard"
        back_page:  Nama page tujuan saat tombol ditekan
    """
    from utils.helper import go_to

    c1, c2, c3 = st.columns([0.6, 9, 1.4])

    with c1:
        st.markdown(
            f"<div style='padding:0.9rem 0 0 1rem; font-size:1.7rem; line-height:1;'>{icon}</div>",
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            f"""<div style='padding:0.65rem 0;'>
                <div style='font-size:1rem; font-weight:600; color:#f0f8ff;'>{title}</div>
                <div style='font-size:0.76rem; color:#a8cef0;'>{subtitle}</div>
            </div>""",
            unsafe_allow_html=True,
        )

    with c3:
        st.markdown("<div style='padding:0.6rem 0;'>", unsafe_allow_html=True)
        if st.button(back_label, key=f"back_{back_page}"):
            go_to(back_page)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<hr class='hr' style='margin:0;'>", unsafe_allow_html=True)


def page_open():
    """Buka wrapper .page-bg."""
    st.markdown('<div class="page-bg">', unsafe_allow_html=True)


def content_open():
    """Buka wrapper .content."""
    st.markdown('<div class="content">', unsafe_allow_html=True)


def page_close():
    """Tutup wrapper .page-bg dan .content."""
    st.markdown('</div></div>', unsafe_allow_html=True)