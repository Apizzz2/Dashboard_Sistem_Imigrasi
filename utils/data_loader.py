import pandas as pd


def prepare_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalisasi DataFrame mentah hasil upload CSV.
    - Strip dan lowercase nama kolom
    - Replace spasi dengan underscore pada nama kolom

    Args:
        df: DataFrame mentah dari pd.read_csv()

    Returns:
        DataFrame dengan kolom yang sudah dinormalisasi
    """
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df


def load_evaluasi(df: pd.DataFrame) -> pd.DataFrame:
    """
    Persiapkan DataFrame untuk halaman Evaluasi Pelayanan.
    - Parse kolom waktu ke datetime
    - Isi nilai kosong dimensi_servqual dengan 'Umum'

    Args:
        df: DataFrame dari session_state

    Returns:
        DataFrame siap pakai untuk halaman evaluasi
    """
    df = df.copy()
    df["waktu"] = pd.to_datetime(df["waktu"], errors="coerce")
    df["dimensi_servqual"] = df["dimensi_servqual"].fillna("Umum")
    return df


def load_pengaruh(df: pd.DataFrame) -> pd.DataFrame:
    """
    Persiapkan DataFrame untuk halaman Pengaruh Kualitas.
    Sama dengan load_evaluasi — fungsi terpisah untuk fleksibilitas
    jika kedua halaman kelak membutuhkan preprocessing berbeda.

    Args:
        df: DataFrame dari session_state

    Returns:
        DataFrame siap pakai untuk halaman pengaruh
    """
    df = df.copy()
    df["waktu"] = pd.to_datetime(df["waktu"], errors="coerce")
    df["dimensi_servqual"] = df["dimensi_servqual"].fillna("Umum")
    return df


def explode_dimensi(df: pd.DataFrame) -> pd.DataFrame:
    """
    Explode kolom dimensi_servqual yang berisi nilai comma-separated
    menjadi satu baris per dimensi, lalu buang nilai 'Umum' dan string kosong.

    Contoh:
        "Reliability, Assurance" → dua baris terpisah

    Args:
        df: DataFrame dengan kolom dimensi_servqual sudah diisi (tidak NaN)

    Returns:
        DataFrame hasil explode, tanpa baris 'Umum' atau kosong
    """
    df = df.copy()
    df["dimensi_servqual"] = df["dimensi_servqual"].str.split(", ")
    df = df.explode("dimensi_servqual")
    df = df[~df["dimensi_servqual"].isin(["Umum", ""])]
    return df


def get_summary_stats(df: pd.DataFrame) -> dict:
    """
    Hitung statistik ringkasan dari DataFrame ulasan.

    Args:
        df: DataFrame ulasan (belum diexplode)

    Returns:
        Dict berisi:
            total (int), rata (float),
            pos (int), neg (int), net (int)
    """
    total = len(df)
    rata  = df["rating"].mean()
    pos   = len(df[df["sentimen"] == "Positif"])
    neg   = len(df[df["sentimen"] == "Negatif"])
    net   = len(df[df["sentimen"] == "Netral"])
    return {"total": total, "rata": rata, "pos": pos, "neg": neg, "net": net}


def get_rata_per_dimensi(df_dim: pd.DataFrame) -> pd.DataFrame:
    """
    Hitung rata-rata rating per dimensi SERVQUAL dari DataFrame yang sudah diexplode.

    Args:
        df_dim: DataFrame hasil explode_dimensi()

    Returns:
        DataFrame dengan kolom ['Dimensi', 'Rating'], diurutkan ascending
    """
    rata_dim = (
        df_dim.groupby("dimensi_servqual")["rating"]
        .mean()
        .sort_values()
        .reset_index()
    )
    rata_dim.columns = ["Dimensi", "Rating"]
    return rata_dim


def get_gap_data(rata_dim: pd.DataFrame) -> pd.DataFrame:
    """
    Hitung gap analysis antara harapan (5.0) dan realisasi per dimensi.

    Args:
        rata_dim: DataFrame hasil get_rata_per_dimensi()

    Returns:
        DataFrame dengan kolom ['Dimensi', 'Harapan', 'Realisasi', 'Gap', 'Gap %'],
        diurutkan ascending berdasarkan Realisasi
    """
    records = [
        {
            "Dimensi":    row["Dimensi"],
            "Harapan":    5.0,
            "Realisasi":  round(row["Rating"], 2),
            "Gap":        round(row["Rating"] - 5.0, 2),
            "Gap %":      round((row["Rating"] - 5.0) / 5.0 * 100, 1),
        }
        for _, row in rata_dim.iterrows()
    ]
    return pd.DataFrame(records).sort_values("Realisasi")