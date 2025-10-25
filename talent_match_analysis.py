import streamlit as st
import pandas as pd
import json

# --- 1. Data JSON (Ditempelkan dari Input Pengguna) ---
DATA_JSON = [
    {
        "employee_id": "EMP001", "directorate": "Commercial", "role": "Data Analyst", "grade": "V",
        "tgv_name": "Cognitive", "tv_name": "Faxtor", "baseline_score": 55, "user_score": 82,
        "tv_match_rate": "149.09", "tgv_match_rate": "114.38", "final_match_rate": "122.19"
    },
    {
        "employee_id": "EMP001", "directorate": "Commercial", "role": "Data Analyst", "grade": "V",
        "tgv_name": "Cognitive", "tv_name": "IQ", "baseline_score": 105, "user_score": 125,
        "tv_match_rate": "119.05", "tgv_match_rate": "114.38", "final_match_rate": "122.19"
    },
    {
        "employee_id": "EMP001", "directorate": "Commercial", "role": "Data Analyst", "grade": "V",
        "tgv_name": "Cognitive", "tv_name": "Pauli", "baseline_score": 60, "user_score": 75,
        "tv_match_rate": "75.00", "tgv_match_rate": "114.38", "final_match_rate": "122.19"
    },
    {
        "employee_id": "EMP001", "directorate": "Commercial", "role": "Data Analyst", "grade": "V",
        "tgv_name": "Personality", "tv_name": "Papi_N", "baseline_score": 4, "user_score": 8,
        "tv_match_rate": "200.00", "tgv_match_rate": "130.00", "final_match_rate": "122.19"
    },
    {
        "employee_id": "EMP001", "directorate": "Commercial", "role": "Data Analyst", "grade": "V",
        "tgv_name": "Personality", "tv_name": "Papi_I", "baseline_score": 5, "user_score": 7,
        "tv_match_rate": "140.00", "tgv_match_rate": "130.00", "final_match_rate": "122.19"
    },
    {
        "employee_id": "EMP001", "directorate": "Commercial", "role": "Data Analyst", "grade": "V",
        "tgv_name": "Personality", "tv_name": "Papi_L", "baseline_score": 6, "user_score": 3,
        "tv_match_rate": "50.00", "tgv_match_rate": "130.00", "final_match_rate": "122.19"
    },
    {
        "employee_id": "EMP003", "directorate": "Operations & IT", "role": None, "grade": "III",
        "tgv_name": "Cognitive", "tv_name": "Faxtor", "baseline_score": 55, "user_score": 95,
        "tv_match_rate": "172.73", "tgv_match_rate": "115.51", "final_match_rate": "115.51"
    },
    {
        "employee_id": "EMP003", "directorate": "Operations & IT", "role": None, "grade": "III",
        "tgv_name": "Cognitive", "tv_name": "IQ", "baseline_score": 105, "user_score": 130,
        "tv_match_rate": "123.81", "tgv_match_rate": "115.51", "final_match_rate": "115.51"
    },
    {
        "employee_id": "EMP003", "directorate": "Operations & IT", "role": None, "grade": "III",
        "tgv_name": "Cognitive", "tv_name": "Pauli", "baseline_score": 60, "user_score": 90,
        "tv_match_rate": "50.00", "tgv_match_rate": "115.51", "final_match_rate": "115.51"
    },
    {
        "employee_id": "EMP002", "directorate": "Commercial", "role": None, "grade": None,
        "tgv_name": "Cognitive", "tv_name": "Pauli", "baseline_score": 60, "user_score": 60,
        "tv_match_rate": "100.00", "tgv_match_rate": "100.00", "final_match_rate": "100.00"
    },
    {
        "employee_id": "EMP002", "directorate": "Commercial", "role": None, "grade": None,
        "tgv_name": "Cognitive", "tv_name": "IQ", "baseline_score": 105, "user_score": 105,
        "tv_match_rate": "100.00", "tgv_match_rate": "100.00", "final_match_rate": "100.00"
    },
    {
        "employee_id": "EMP002", "directorate": "Commercial", "role": None, "grade": None,
        "tgv_name": "Cognitive", "tv_name": "Faxtor", "baseline_score": 55, "user_score": 55,
        "tv_match_rate": "100.00", "tgv_match_rate": "100.00", "final_match_rate": "100.00"
    },
    {
        "employee_id": "EMP002", "directorate": "Commercial", "role": None, "grade": None,
        "tgv_name": "Competency", "tv_name": "Innovation & Digital Solutions", "baseline_score": 2, "user_score": 2,
        "tv_match_rate": "100.00", "tgv_match_rate": "100.00", "final_match_rate": "100.00"
    },
    {
        "employee_id": "EMP002", "directorate": "Commercial", "role": None, "grade": None,
        "tgv_name": "Competency", "tv_name": "Quality & Data Driven", "baseline_score": 3, "user_score": 3,
        "tv_match_rate": "100.00", "tgv_match_rate": "100.00", "final_match_rate": "100.00"
    },
    {
        "employee_id": "EMP002", "directorate": "Commercial", "role": None, "grade": None,
        "tgv_name": "Personality", "tv_name": "Papi_I", "baseline_score": 5, "user_score": 5,
        "tv_match_rate": "100.00", "tgv_match_rate": "100.00", "final_match_rate": "100.00"
    },
    {
        "employee_id": "EMP002", "directorate": "Commercial", "role": None, "grade": None,
        "tgv_name": "Personality", "tv_name": "Papi_L", "baseline_score": 6, "user_score": 6,
        "tv_match_rate": "100.00", "tgv_match_rate": "100.00", "final_match_rate": "100.00"
    },
    {
        "employee_id": "EMP002", "directorate": "Commercial", "role": None, "grade": None,
        "tgv_name": "Personality", "tv_name": "Papi_N", "baseline_score": 4, "user_score": 4,
        "tv_match_rate": "100.00", "tgv_match_rate": "100.00", "final_match_rate": "100.00"
    }
]

# --- 2. Fungsi Pemrosesan Data ---
@st.cache_data
def load_and_process_data(data):
    """Mengubah JSON menjadi DataFrame dan memastikan tipe data numerik."""
    df = pd.DataFrame(data)
    
    # Konversi kolom match rate ke float
    match_cols = ['tv_match_rate', 'tgv_match_rate', 'final_match_rate']
    for col in match_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
        
    # Isi nilai NULL/None dengan string 'N/A' untuk tampilan
    df = df.fillna('N/A')
    
    return df

# --- 3. Konfigurasi Halaman Streamlit ---
st.set_page_config(
    page_title="Talent Match Intelligence (TMI) Demo",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("💡 Talent Match Intelligence from supabase Postgres")
st.markdown("Dashboard ini menampilkan detail Match Rate karyawan per **Talent Variable (TV)** berdasarkan data input.")

# Memuat dan memproses data
df = load_and_process_data(DATA_JSON)

# --- 4. Sidebar dan Filter ---
st.sidebar.header("Filter Karyawan")

# Filter Karyawan
employee_list = sorted(df['employee_id'].unique())
selected_employee_id = st.sidebar.selectbox(
    "Pilih Employee ID",
    employee_list
)

# Terapkan Filter
df_filtered = df[df['employee_id'] == selected_employee_id]

if df_filtered.empty:
    st.error("Data tidak ditemukan untuk Employee ID ini.")
    st.stop()


# --- 5. Tampilan Ringkasan Utama (Metrik) ---
st.header("Ringkasan Karyawan")

# Ambil data demografi & metrik final (mengambil baris pertama)
demography = df_filtered.iloc[0]
final_match = demography['final_match_rate']

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="Direktorat", value=demography['directorate'])
with col2:
    st.metric(label="Posisi (Role)", value=demography['role'])
with col3:
    st.metric(label="Grade/Level", value=demography['grade'])
with col4:
    # Hanya tampilkan nilai jika bukan 'N/A'
    display_value = f"{final_match:.2f}%" if isinstance(final_match, (int, float)) else final_match
    st.metric(label="**Final Match Rate**", value=display_value)
    
# ---
st.divider()
# ---

# --- 6. Tampilan Detail Per Talent Variable (TV) ---
st.header("Detail Match Rate per Talent Variable (TV)")

# Kolom yang akan ditampilkan sesuai urutan gambar
display_cols = [
    'tgv_name', 
    'tv_name', 
    'baseline_score', 
    'user_score', 
    'tv_match_rate', 
    'tgv_match_rate', 
    'final_match_rate'
]

# Rename kolom agar sesuai dengan tampilan gambar
column_mapping = {
    'tgv_name': 'TGV Name',
    'tv_name': 'TV Name',
    'baseline_score': 'Baseline Score',
    'user_score': 'Candidate Score',
    'tv_match_rate': 'TV Match %',
    'tgv_match_rate': 'TGV Avg. Match %',
    'final_match_rate': 'Weighted Overall Match %'
}

# Persiapan DataFrame untuk tampilan
df_display = df_filtered[display_cols].rename(columns=column_mapping)

# Fungsi Styling untuk Match Rate
def style_match_rate(v):
    if not isinstance(v, (int, float)):
        return '' # Jangan beri warna pada N/A
    if v >= 100:
        return 'background-color: #d4edda; color: #155724; font-weight: bold;' # Hijau (>100% Match)
    elif v >= 90:
        return 'background-color: #fff3cd; color: #856404;' # Kuning (90%-100% Match)
    else:
        return 'background-color: #f8d7da; color: #721c24;' # Merah (<90% Match)

# Tampilkan data dengan styling
st.dataframe(
    df_display.style.applymap(
        style_match_rate, subset=['TV Match %', 'TGV Avg. Match %', 'Weighted Overall Match %']
    ).format({
        'TV Match %': lambda x: f"{x:.2f}%" if isinstance(x, (int, float)) else x,
        'TGV Avg. Match %': lambda x: f"{x:.2f}%" if isinstance(x, (int, float)) else x,
        'Weighted Overall Match %': lambda x: f"{x:.2f}%" if isinstance(x, (int, float)) else x,
    }),
    use_container_width=True,
    hide_index=True
)

st.caption("Match Rate 100% menunjukkan skor kandidat sama persis dengan skor Benchmark (Median Rating 5).")