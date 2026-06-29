import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from components.styles import inject_styles
from components.header import topbar, page_open, content_open, page_close
from components.metrics import render_kpi_evaluasi, render_kpi_pengaruh
from components.dashboard_cards import render_menu_cards
from components.dialogs import render_upload_zone, render_info_strip
from components.navigation import render_welcome
from utils.helper import (
    go_to,
    init_session_state,
    pt,
    PBASE,
    status_label,
    tingkat_kepuasan,
    get_rekom,
)
from utils.data_loader import (
    load_evaluasi,
    load_pengaruh,
    explode_dimensi,
    get_summary_stats,
    get_rata_per_dimensi,
    get_gap_data,
)

# ============================================================
# KONFIGURASI HALAMAN
# ============================================================
st.set_page_config(
    page_title="SIPKEI — Sistem Informasi Pelayanan Keimigrasian",
    page_icon="🛂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_styles()
init_session_state()

# ============================================================
# PAGE: WELCOME
# ============================================================
if st.session_state.page == "welcome":
    render_welcome(go_to)

# ============================================================
# PAGE: DASHBOARD
# ============================================================
elif st.session_state.page == "dashboard":
    page_open()
    topbar(
        "🛂",
        "SIPKEI — Dashboard",
        "Sistem Informasi Pelayanan Keimigrasian · Langsa",
        "← Beranda",
        "welcome",
    )
    content_open()

    if st.session_state.data_ulasan.empty:
        render_upload_zone()

    else:
        df = st.session_state.data_ulasan.copy()
        stats = get_summary_stats(df)

        render_info_strip(
            stats["total"],
            stats["rata"],
            stats["pos"],
            stats["neg"],
            stats["net"],
        )

        st.markdown('<div class="sec-head">Pilih Modul Analisis</div>',
                    unsafe_allow_html=True)
        render_menu_cards(go_to)

        # ── RINGKASAN CEPAT ──
        st.markdown(
            '<div class="sec-head" style="margin-top:2rem;">Ringkasan Cepat</div>',
            unsafe_allow_html=True,
        )
        ca, cb = st.columns(2)

        with ca:
            rc = df["rating"].value_counts().sort_index().reset_index()
            rc.columns = ["Rating", "Jumlah"]
            fig = px.bar(
                rc, x="Rating", y="Jumlah",
                title="Distribusi Rating",
                color="Rating",
                color_continuous_scale=["#e74c3c", "#e67e22", "#f1c40f", "#2ecc71", "#1e8bc3"],
                text="Jumlah",
            )
            fig.update_traces(textposition="outside", textfont_color="#a8cef0")
            fig.update_layout(
                **PBASE,
                coloraxis_showscale=False,
                showlegend=False,
                yaxis_range=[0, rc["Jumlah"].max() * 1.2],
            )
            st.plotly_chart(fig, use_container_width=True)

        with cb:
            sc = df["sentimen"].value_counts().reset_index()
            sc.columns = ["Sentimen", "Jumlah"]
            fig2 = px.pie(
                sc, values="Jumlah", names="Sentimen",
                title="Proporsi Sentimen",
                color="Sentimen",
                color_discrete_map={
                    "Positif": "#27ae60",
                    "Netral":  "#f39c12",
                    "Negatif": "#e74c3c",
                },
                hole=0.5,
            )
            fig2.update_traces(textinfo="percent+label", textfont_size=11)
            fig2.update_layout(**PBASE)
            st.plotly_chart(fig2, use_container_width=True)

    page_close()

# ============================================================
# PAGE: EVALUASI PELAYANAN
# ============================================================
elif st.session_state.page == "evaluasi":
    if st.session_state.data_ulasan.empty:
        go_to("dashboard")

    df     = load_evaluasi(st.session_state.data_ulasan)
    df_dim = explode_dimensi(df)
    stats  = get_summary_stats(df)
    rata_dim = get_rata_per_dimensi(df_dim)

    total = stats["total"]
    rata  = stats["rata"]
    pos   = stats["pos"]
    neg   = stats["neg"]

    page_open()
    topbar(
        "📋",
        "Evaluasi Pelayanan Administrasi",
        "Kantor Imigrasi Kelas II TPI Langsa · Analisis Kualitas Layanan",
        "← Dashboard",
        "dashboard",
    )
    content_open()

    # ── KPI CARDS ──
    render_kpi_evaluasi(total, rata, pos, neg, status_label(rata))

    # ── DISTRIBUSI & SENTIMEN ──
    st.markdown(
        '<div class="sec-head">Distribusi Rating &amp; Sentimen</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)

    with c1:
        rc = df["rating"].value_counts().sort_index().reset_index()
        rc.columns = ["Rating", "Jumlah"]
        fig = px.bar(
            rc, x="Rating", y="Jumlah",
            title="Distribusi Rating Masyarakat",
            color="Rating",
            color_continuous_scale=["#c0392b", "#e67e22", "#f1c40f", "#2ecc71", "#1e8bc3"],
            text="Jumlah",
        )
        fig.update_traces(textposition="outside", textfont_color="#d6eaf8")
        fig.update_layout(
            **PBASE,
            coloraxis_showscale=False,
            showlegend=False,
            yaxis_range=[0, rc["Jumlah"].max() * 1.25],
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        sc = df["sentimen"].value_counts().reset_index()
        sc.columns = ["Sentimen", "Jumlah"]
        fig2 = px.pie(
            sc, values="Jumlah", names="Sentimen",
            title="Proporsi Sentimen Ulasan",
            color="Sentimen",
            color_discrete_map={
                "Positif": "#27ae60",
                "Netral":  "#f39c12",
                "Negatif": "#e74c3c",
            },
            hole=0.48,
        )
        fig2.update_traces(
            textinfo="percent+label",
            textfont_size=12,
            marker=dict(line=dict(color="rgba(0,0,0,0)", width=0)),
        )
        fig2.update_layout(**PBASE)
        st.plotly_chart(fig2, use_container_width=True)

    # ── TREN WAKTU ──
    st.markdown('<div class="sec-head">Tren Waktu</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    df_t = df.dropna(subset=["waktu"]).copy()
    if not df_t.empty:
        df_t["bulan"] = df_t["waktu"].dt.to_period("M").astype(str)
        tren = df_t.groupby("bulan").agg(
            rata_rating=("rating", "mean"),
            jumlah=("rating", "count"),
        ).reset_index()

        with c1:
            fig3 = go.Figure()
            fig3.add_trace(go.Scatter(
                x=tren["bulan"], y=tren["rata_rating"],
                mode="lines+markers", name="Rating",
                line=dict(color="#56a0e0", width=2.5),
                marker=dict(size=7, color="#56a0e0",
                            line=dict(color="#f0f8ff", width=1.5)),
                fill="tozeroy", fillcolor="rgba(86,160,224,0.07)",
            ))
            fig3.add_hline(
                y=rata, line_dash="dot", line_color="#f4c430", line_width=1.5,
                annotation_text=f"Avg {rata:.2f}",
                annotation_font=dict(color="#f4c430", size=11),
                annotation_position="right",
            )
            fig3.update_layout(
                **PBASE,
                title="Tren Rating per Bulan",
                yaxis_range=[0, 5.6],
                xaxis_tickangle=-35,
            )
            st.plotly_chart(fig3, use_container_width=True)

        with c2:
            fig4 = px.bar(
                tren, x="bulan", y="jumlah",
                title="Volume Ulasan per Bulan",
                color="jumlah",
                color_continuous_scale=["#1a3a6b", "#2d7dd2", "#56a0e0"],
                text="jumlah",
            )
            fig4.update_traces(textposition="outside", textfont_color="#d6eaf8")
            fig4.update_layout(
                **PBASE,
                coloraxis_showscale=False,
                xaxis_tickangle=-35,
                yaxis_range=[0, tren["jumlah"].max() * 1.25],
            )
            st.plotly_chart(fig4, use_container_width=True)
    else:
        st.info("Data kolom 'waktu' tidak dapat diparse — tren tidak tersedia.")

    # ── DIMENSI SERVQUAL ──
    st.markdown(
        '<div class="sec-head">Analisis Dimensi SERVQUAL</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)

    with c1:
        fig5 = px.bar(
            rata_dim, x="Rating", y="Dimensi", orientation="h",
            title="Rata-rata Rating per Dimensi",
            color="Rating",
            color_continuous_scale=["#c0392b", "#e67e22", "#27ae60"],
            range_color=[1, 5],
            text=[f"{v:.2f}" for v in rata_dim["Rating"]],
        )
        fig5.update_traces(textposition="outside", textfont_color="#d6eaf8")
        fig5.update_layout(**PBASE, coloraxis_showscale=False, xaxis_range=[0, 5.9])
        st.plotly_chart(fig5, use_container_width=True)

    with c2:
        jml_dim = (
            df_dim.groupby("dimensi_servqual")
            .size()
            .sort_values(ascending=False)
            .reset_index()
        )
        jml_dim.columns = ["Dimensi", "Jumlah"]
        fig6 = px.bar(
            jml_dim, x="Jumlah", y="Dimensi", orientation="h",
            title="Jumlah Ulasan per Dimensi",
            color="Jumlah",
            color_continuous_scale=["#1a3a6b", "#2d7dd2", "#a8cef0"],
            text="Jumlah",
        )
        fig6.update_traces(textposition="outside", textfont_color="#d6eaf8")
        fig6.update_layout(
            **PBASE,
            coloraxis_showscale=False,
            xaxis_range=[0, jml_dim["Jumlah"].max() * 1.25],
        )
        st.plotly_chart(fig6, use_container_width=True)

    # ── SEBARAN SENTIMEN PER DIMENSI ──
    st.markdown(
        '<div class="sec-head">Sebaran Sentimen per Dimensi</div>',
        unsafe_allow_html=True,
    )
    sent_dim = (
        df_dim.groupby(["dimensi_servqual", "sentimen"])
        .size()
        .reset_index(name="jumlah")
    )
    fig_sd = px.bar(
        sent_dim, x="dimensi_servqual", y="jumlah", color="sentimen",
        title="Komposisi Sentimen per Dimensi SERVQUAL",
        labels={"dimensi_servqual": "Dimensi", "jumlah": "Jumlah Ulasan"},
        color_discrete_map={
            "Positif": "#27ae60",
            "Netral":  "#f39c12",
            "Negatif": "#e74c3c",
        },
        barmode="stack",
        text_auto=True,
    )
    fig_sd.update_layout(**PBASE, xaxis_tickangle=-15)
    st.plotly_chart(fig_sd, use_container_width=True)

    # ── REKOMENDASI ──
    st.markdown("<hr class='hr'>", unsafe_allow_html=True)
    st.markdown(
        '<div class="sec-head">💡 Rekomendasi Perbaikan Otomatis</div>',
        unsafe_allow_html=True,
    )

    if not rata_dim.empty:
        dim_lemah = rata_dim.iloc[0]["Dimensi"]
        dim_kuat  = rata_dim.iloc[-1]["Dimensi"]
        val_lemah = rata_dim.iloc[0]["Rating"]
        val_kuat  = rata_dim.iloc[-1]["Rating"]

        cc1, cc2 = st.columns(2)
        with cc1:
            items = "\n".join([f"<li>{r}</li>" for r in get_rekom(dim_lemah)])
            st.markdown(
                f"""<div class="rekom-card warn">
                    <h4>⚠️ Perlu Ditingkatkan: {dim_lemah} — {val_lemah:.2f}/5.0</h4>
                    <ul style="padding-left:1.2rem; margin:0;">{items}</ul>
                </div>""",
                unsafe_allow_html=True,
            )
        with cc2:
            st.markdown(
                f"""<div class="rekom-card good">
                    <h4>✅ Dimensi Terbaik: {dim_kuat} — {val_kuat:.2f}/5.0</h4>
                    <ul style="padding-left:1.2rem; margin:0;">
                        <li>Pertahankan standar pelayanan yang sudah baik</li>
                        <li>Jadikan sebagai benchmark untuk dimensi lain</li>
                        <li>Dokumentasikan SOP terbaik agar dapat direplikasi</li>
                    </ul>
                </div>""",
                unsafe_allow_html=True,
            )

        # Prioritas semua dimensi
        st.markdown('<div style="margin-top:1rem;"></div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="sec-head">Prioritas Perbaikan Semua Dimensi</div>',
            unsafe_allow_html=True,
        )
        cols = st.columns(len(rata_dim))
        for i, (_, row) in enumerate(rata_dim.iterrows()):
            color = (
                "#e74c3c" if row["Rating"] < 3
                else "#f39c12" if row["Rating"] < 4
                else "#27ae60"
            )
            with cols[i]:
                st.markdown(
                    f"""<div style="background:rgba(13,33,68,0.7);
                                border:1px solid rgba(86,160,224,0.2);
                                border-top:3px solid {color};
                                border-radius:10px; padding:1rem; text-align:center;">
                        <div style="font-size:1.4rem; font-weight:700; color:{color};">
                            {row['Rating']:.2f}
                        </div>
                        <div style="font-size:0.75rem; color:#a8cef0; margin-top:0.3rem;">
                            {row['Dimensi']}
                        </div>
                    </div>""",
                    unsafe_allow_html=True,
                )

    # ── TABEL ULASAN NEGATIF ──
    st.markdown("<hr class='hr'>", unsafe_allow_html=True)
    st.markdown(
        '<div class="sec-head">💬 Ulasan Negatif yang Perlu Diperhatikan</div>',
        unsafe_allow_html=True,
    )
    df_neg = df[df["sentimen"] == "Negatif"][
        ["nama_reviewer", "rating", "ulasan", "waktu", "dimensi_servqual"]
    ].sort_values("rating")

    if not df_neg.empty:
        st.dataframe(df_neg, use_container_width=True, height=280)
        st.markdown(
            f"<p style='font-size:0.82rem; color:#a8cef0;'>"
            f"Total: {len(df_neg)} ulasan negatif "
            f"({len(df_neg) / total * 100:.1f}% dari semua ulasan)</p>",
            unsafe_allow_html=True,
        )
    else:
        st.success("🎉 Tidak ada ulasan negatif — semua ulasan bersifat positif atau netral!")

    page_close()

# ============================================================
# PAGE: PENGARUH KUALITAS LAYANAN
# ============================================================
elif st.session_state.page == "pengaruh":
    if st.session_state.data_ulasan.empty:
        go_to("dashboard")

    df       = load_pengaruh(st.session_state.data_ulasan)
    df_dim   = explode_dimensi(df)
    stats    = get_summary_stats(df)
    rata_per = df_dim.groupby("dimensi_servqual")["rating"].mean()
    rata_dim = get_rata_per_dimensi(df_dim)
    df_gap   = get_gap_data(rata_dim)

    total    = stats["total"]
    rata     = stats["rata"]
    dim_list = rata_per.index.tolist()
    val_list = rata_per.values.tolist()
    best_dim  = rata_per.idxmax() if len(rata_per) > 0 else "-"
    worst_dim = rata_per.idxmin() if len(rata_per) > 0 else "-"

    page_open()
    topbar(
        "📈",
        "Pengaruh Kualitas Layanan",
        "Kantor Imigrasi Kelas II TPI Langsa · Analisis Dampak Dimensi SERVQUAL",
        "← Dashboard",
        "dashboard",
    )
    content_open()

    # ── KPI CARDS ──
    pos_pct = stats["pos"] / total * 100 if total else 0
    render_kpi_pengaruh(rata, pos_pct, best_dim, worst_dim)

    # ── RADAR & STACKED BAR ──
    st.markdown(
        '<div class="sec-head">Radar SERVQUAL &amp; Sebaran Sentimen</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)

    with c1:
        if len(dim_list) >= 3:
            r_vals = val_list + [val_list[0]]
            r_cats = dim_list + [dim_list[0]]
            fig_r = go.Figure()
            fig_r.add_trace(go.Scatterpolar(
                r=r_vals, theta=r_cats,
                fill="toself", name="Realisasi",
                line=dict(color="#56a0e0", width=2.5),
                fillcolor="rgba(86,160,224,0.15)",
                marker=dict(size=7, color="#56a0e0"),
            ))
            fig_r.add_trace(go.Scatterpolar(
                r=[5] * len(dim_list) + [5],
                theta=r_cats,
                fill="toself", name="Harapan (5.0)",
                line=dict(color="rgba(168,206,240,0.3)", width=1.5, dash="dot"),
                fillcolor="rgba(168,206,240,0.04)",
            ))
            fig_r.update_layout(
                **PBASE,
                title="Radar Kualitas Pelayanan (SERVQUAL)",
                polar=dict(
                    bgcolor="rgba(7,15,30,0.7)",
                    radialaxis=dict(
                        visible=True, range=[0, 5],
                        gridcolor="rgba(86,160,224,0.15)",
                        tickfont=dict(color="#a8cef0", size=9),
                    ),
                    angularaxis=dict(
                        gridcolor="rgba(86,160,224,0.15)",
                        tickfont=dict(color="#f0f8ff", size=10),
                    ),
                ),
            )
            st.plotly_chart(fig_r, use_container_width=True)
        else:
            st.info("Butuh minimal 3 dimensi untuk radar chart.")

    with c2:
        sent_dim = (
            df_dim.groupby(["dimensi_servqual", "sentimen"])
            .size()
            .reset_index(name="jumlah")
        )
        fig_s = px.bar(
            sent_dim, x="dimensi_servqual", y="jumlah", color="sentimen",
            title="Sebaran Sentimen per Dimensi",
            labels={"dimensi_servqual": "Dimensi", "jumlah": "Jumlah"},
            color_discrete_map={
                "Positif": "#27ae60",
                "Netral":  "#f39c12",
                "Negatif": "#e74c3c",
            },
            barmode="stack",
        )
        fig_s.update_layout(**PBASE, xaxis_tickangle=-15)
        st.plotly_chart(fig_s, use_container_width=True)

    # ── GAP ANALYSIS & HEATMAP ──
    st.markdown(
        '<div class="sec-head">Gap Analysis &amp; Heatmap Sentimen</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)

    with c1:
        fig_gap = go.Figure()
        fig_gap.add_trace(go.Bar(
            name="Harapan (5.0)",
            x=df_gap["Dimensi"], y=df_gap["Harapan"],
            marker_color="rgba(86,160,224,0.22)",
            marker_line=dict(color="rgba(86,160,224,0.4)", width=1.5),
        ))
        fig_gap.add_trace(go.Bar(
            name="Realisasi",
            x=df_gap["Dimensi"], y=df_gap["Realisasi"],
            marker_color="#2d7dd2",
            text=[f"{v:.2f}" for v in df_gap["Realisasi"]],
            textposition="outside",
            textfont=dict(color="#d6eaf8", size=11),
        ))
        fig_gap.update_layout(
            **PBASE,
            title="Gap Analysis — Harapan vs Realisasi",
            barmode="group",
            yaxis_range=[0, 5.9],
            xaxis_tickangle=-15,
        )
        st.plotly_chart(fig_gap, use_container_width=True)

    with c2:
        try:
            pivot = (
                df_dim.groupby(["dimensi_servqual", "sentimen"])
                .size()
                .unstack(fill_value=0)
            )
            pivot_pct = pivot.div(pivot.sum(axis=1), axis=0) * 100
            fig_h = px.imshow(
                pivot_pct,
                title="Persentase Sentimen per Dimensi (%)",
                color_continuous_scale=["#c0392b", "#e67e22", "#27ae60"],
                aspect="auto",
                text_auto=".1f",
                labels=dict(color="Persen (%)"),
            )
            fig_h.update_traces(textfont=dict(color="#f0f8ff", size=11))
            fig_h.update_layout(**PBASE)
            st.plotly_chart(fig_h, use_container_width=True)
        except Exception as e:
            st.info(f"Heatmap tidak tersedia: {e}")

    # ── TREN SENTIMEN & TABEL GAP ──
    st.markdown(
        '<div class="sec-head">Tren Sentimen &amp; Tabel Analisis</div>',
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns([1.2, 0.8])

    with c1:
        df_t = df.dropna(subset=["waktu"]).copy()
        if not df_t.empty:
            df_t["bulan"] = df_t["waktu"].dt.to_period("M").astype(str)
            ts = (
                df_t.groupby(["bulan", "sentimen"])
                .size()
                .unstack(fill_value=0)
                .reset_index()
            )
            fig_ts = go.Figure()
            warna = {"Positif": "#27ae60", "Netral": "#f39c12", "Negatif": "#e74c3c"}
            for s in ["Positif", "Netral", "Negatif"]:
                if s in ts.columns:
                    fig_ts.add_trace(go.Scatter(
                        x=ts["bulan"], y=ts[s],
                        mode="lines+markers", name=s,
                        line=dict(color=warna[s], width=2.5),
                        marker=dict(size=7, color=warna[s],
                                    line=dict(color="#f0f8ff", width=1.5)),
                    ))
            fig_ts.update_layout(
                **PBASE,
                title="Tren Sentimen Ulasan per Bulan",
                xaxis_tickangle=-35,
            )
            st.plotly_chart(fig_ts, use_container_width=True)
        else:
            st.info("Data waktu tidak tersedia untuk tren sentimen.")

    with c2:
        st.markdown(
            "<div style='font-size:0.9rem; font-weight:600; color:#f0f8ff; "
            "margin-bottom:0.5rem;'>📊 Tabel Gap SERVQUAL</div>",
            unsafe_allow_html=True,
        )
        styled = (
            df_gap.style
            .format({
                "Harapan":    "{:.2f}",
                "Realisasi":  "{:.2f}",
                "Gap":        "{:.2f}",
                "Gap %":      "{:.1f}%",
            })
            .background_gradient(cmap="RdYlGn",   subset=["Realisasi"], vmin=1, vmax=5)
            .background_gradient(cmap="RdYlGn_r", subset=["Gap"],       vmin=-5, vmax=0)
        )
        st.dataframe(styled, use_container_width=True, height=220)

    # ── FILTER ULASAN ──
    st.markdown("<hr class='hr'>", unsafe_allow_html=True)
    st.markdown(
        '<div class="sec-head">🔍 Filter &amp; Cari Ulasan</div>',
        unsafe_allow_html=True,
    )
    fa, fb, fc = st.columns([2, 1, 1])
    with fa:
        filter_s = st.multiselect(
            "Filter Sentimen",
            options=df["sentimen"].unique().tolist(),
            default=df["sentimen"].unique().tolist(),
            key="fs_pen",
        )
    with fb:
        filter_r = st.slider("Minimal Rating", 1, 5, 1, key="fr_pen")
    with fc:
        dim_opts = ["Semua"] + df_dim["dimensi_servqual"].unique().tolist()
        filter_d = st.selectbox("Dimensi SERVQUAL", options=dim_opts, key="fd_pen")

    df_f = df[(df["sentimen"].isin(filter_s)) & (df["rating"] >= filter_r)].copy()
    if filter_d != "Semua":
        df_f = df_f[df_f["dimensi_servqual"].str.contains(filter_d, na=False)]

    st.markdown(
        f"<p style='font-size:0.85rem; color:#a8cef0;'>"
        f"Menampilkan <b style='color:#f0f8ff;'>{len(df_f)}</b> dari "
        f"<b style='color:#f0f8ff;'>{total}</b> ulasan</p>",
        unsafe_allow_html=True,
    )
    st.dataframe(
        df_f[["nama_reviewer", "rating", "sentimen", "dimensi_servqual", "ulasan", "waktu"]],
        use_container_width=True,
        height=300,
    )

    # ── INSIGHT KORELASI ──
    st.markdown("<hr class='hr'>", unsafe_allow_html=True)
    st.markdown(
        '<div class="sec-head">🔗 Insight Korelasi Kualitas</div>',
        unsafe_allow_html=True,
    )

    if len(df_gap) > 0:
        rata_gap          = df_gap["Gap"].mean()
        dim_gap_terbesar  = df_gap.loc[df_gap["Gap"].idxmin(), "Dimensi"]
        gap_val           = df_gap["Gap"].min()

        col_ia, col_ib, col_ic = st.columns(3)

        with col_ia:
            st.markdown(
                f"""<div class="rekom-card" style="border-left:3px solid #56a0e0;">
                    <h4>📉 Gap Terbesar</h4>
                    <p style="font-size:1.5rem; font-weight:700; color:#e74c3c; margin:0.3rem 0;">
                        {dim_gap_terbesar}
                    </p>
                    <p style="font-size:0.85rem; color:#a8cef0; margin:0;">
                        Gap: {gap_val:.2f} dari harapan 5.0
                    </p>
                </div>""",
                unsafe_allow_html=True,
            )

        with col_ib:
            st.markdown(
                f"""<div class="rekom-card" style="border-left:3px solid #f39c12;">
                    <h4>📊 Rata-rata Gap</h4>
                    <p style="font-size:1.5rem; font-weight:700; color:#f39c12; margin:0.3rem 0;">
                        {rata_gap:.2f}
                    </p>
                    <p style="font-size:0.85rem; color:#a8cef0; margin:0;">
                        Selisih rata-rata dari harapan ideal
                    </p>
                </div>""",
                unsafe_allow_html=True,
            )

        with col_ic:
            st.markdown(
                f"""<div class="rekom-card" style="border-left:3px solid #27ae60;">
                    <h4>🎯 Tingkat Kepuasan</h4>
                    <p style="font-size:1.5rem; font-weight:700; color:#27ae60; margin:0.3rem 0;">
                        {tingkat_kepuasan(rata)}
                    </p>
                    <p style="font-size:0.85rem; color:#a8cef0; margin:0;">
                        Rating keseluruhan: {rata:.2f}/5.0
                    </p>
                </div>""",
                unsafe_allow_html=True,
            )

    page_close()