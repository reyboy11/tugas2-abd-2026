from pathlib import Path
import threading

import duckdb
import plotly.express as px
import streamlit as st


# ==========================================
# CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data" / "processed"

POSTINGS_FILE = DATA_DIR / "linkedin_job_postings_cleaned.parquet"
SKILLS_FILE = DATA_DIR / "job_skills_cleaned.parquet"

st.set_page_config(
    page_title="Job Market Analytics",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# CHECK DATA FILES
# ==========================================

required_files = [POSTINGS_FILE, SKILLS_FILE]
missing_files = [str(path) for path in required_files if not path.exists()]

if missing_files:
    st.error("Dataset tidak ditemukan. Periksa lokasi file berikut:")
    for path in missing_files:
        st.write(path)
    st.stop()


# ==========================================
# DUCKDB CONNECTION
# ==========================================

@st.cache_resource(show_spinner="Mempersiapkan koneksi DuckDB...")
def get_connection(postings_path: str, skills_path: str):
    """
    Membuat koneksi DuckDB in-memory dan dua VIEW Parquet.
    Koneksi serta lock digunakan bersama pada sesi Streamlit.
    """

    connection = duckdb.connect(database=":memory:")
    connection.execute("SET preserve_insertion_order = false")

    p_path = Path(postings_path).resolve().as_posix().replace("'", "''")
    s_path = Path(skills_path).resolve().as_posix().replace("'", "''")

    connection.execute(f"""
        CREATE OR REPLACE VIEW job_postings AS
        SELECT *
        FROM read_parquet('{p_path}')
    """)

    connection.execute(f"""
        CREATE OR REPLACE VIEW job_skills AS
        SELECT *
        FROM read_parquet('{s_path}')
    """)

    connection_lock = threading.RLock()
    return connection, connection_lock


try:
    con, db_lock = get_connection(
        str(POSTINGS_FILE),
        str(SKILLS_FILE)
    )
except Exception as error:
    st.error("Koneksi DuckDB atau pembacaan dataset Parquet gagal.")
    st.exception(error)
    st.stop()


# ==========================================
# QUERY EXECUTION
# ==========================================

def run_query(sql, params=()):
    """Menjalankan query dan mengembalikan Pandas DataFrame."""

    with db_lock:
        result = con.execute(sql, list(params)).fetchdf()

    if result is None:
        raise RuntimeError("Query tidak menghasilkan DataFrame.")

    return result


# ==========================================
# HEADER
# ==========================================

st.title("📊 Job Market Analytics")

st.markdown(
    "Interactive Analysis of Job Postings, "
    "Skill Demand, Companies, and Employment Characteristics."
)

st.caption(
    "Data source: LinkedIn Job Postings Dataset | "
    "Powered by DuckDB, Polars, and Streamlit"
)

st.divider()


# ==========================================
# DATE COVERAGE
# ==========================================

date_info = run_query("""
    SELECT
        MIN(first_seen) AS tanggal_awal,
        MAX(first_seen) AS tanggal_akhir
    FROM job_postings
""")

if date_info.empty:
    st.error("Informasi periode data tidak dapat diperoleh.")
    st.stop()

start_date = date_info.iloc[0]["tanggal_awal"]
end_date = date_info.iloc[0]["tanggal_akhir"]

st.info(f"Periode observasi data: {start_date} sampai {end_date}")


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

countries = run_query("""
    SELECT DISTINCT search_country
    FROM job_postings
    WHERE search_country IS NOT NULL
    ORDER BY search_country
""")["search_country"].tolist()

job_types = run_query("""
    SELECT DISTINCT job_type
    FROM job_postings
    WHERE job_type IS NOT NULL
    ORDER BY job_type
""")["job_type"].tolist()

job_levels = run_query("""
    SELECT DISTINCT job_level
    FROM job_postings
    WHERE job_level IS NOT NULL
    ORDER BY job_level
""")["job_level"].tolist()

selected_country = st.sidebar.selectbox(
    "Search Country",
    ["All"] + countries
)

selected_type = st.sidebar.selectbox(
    "Job Type",
    ["All"] + job_types
)

selected_level = st.sidebar.selectbox(
    "Job Level",
    ["All"] + job_levels
)


# ==========================================
# FILTER CONDITIONS
# ==========================================

conditions = []
params = []

if selected_country != "All":
    conditions.append("search_country = ?")
    params.append(selected_country)

if selected_type != "All":
    conditions.append("job_type = ?")
    params.append(selected_type)

if selected_level != "All":
    conditions.append("job_level = ?")
    params.append(selected_level)

where_clause = ""

if conditions:
    where_clause = "WHERE " + " AND ".join(conditions)

filtered_cte = f"""
    WITH filtered_jobs AS (
        SELECT *
        FROM job_postings
        {where_clause}
    )
"""


# ==========================================
# KPI METRICS
# ==========================================

kpi_df = run_query(
    filtered_cte + """
    SELECT
        COUNT(*) AS total_jobs,

        COUNT(DISTINCT company_norm)
        AS total_companies,

        COUNT(DISTINCT search_country)
        AS total_countries,

        (
            SELECT COUNT(DISTINCT s.skill_norm)
            FROM job_skills s
            INNER JOIN filtered_jobs f
            USING(job_link)
            WHERE s.skill_norm IS NOT NULL
              AND TRIM(s.skill_norm) <> ''
        ) AS total_skill_strings,

        (
            SELECT COUNT(*)
            FROM job_skills s
            INNER JOIN filtered_jobs f
            USING(job_link)
        ) AS total_skill_associations

    FROM filtered_jobs
    """,
    tuple(params)
)

if kpi_df is None or kpi_df.empty:
    st.error("Data KPI tidak berhasil diperoleh.")
    st.stop()

kpi = kpi_df.iloc[0]


# ==========================================
# MARKET OVERVIEW
# ==========================================

st.subheader("Market Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Job Postings", f"{kpi['total_jobs']:,.0f}")
c2.metric("Companies", f"{kpi['total_companies']:,.0f}")
c3.metric("Countries", f"{kpi['total_countries']:,.0f}")
c4.metric("Unique Skill Strings", f"{kpi['total_skill_strings']:,.0f}")

st.caption(
    f"Total skill associations: "
    f"{kpi['total_skill_associations']:,.0f}"
)

st.divider()


# ==========================================
# ANALYTICAL QUERIES
# ==========================================

top_skills = run_query(
    filtered_cte + """
    SELECT
        s.skill_norm AS skill,
        COUNT(DISTINCT s.job_link) AS jumlah_lowongan
    FROM job_skills s
    INNER JOIN filtered_jobs f USING(job_link)
    WHERE s.skill_norm IS NOT NULL
      AND TRIM(s.skill_norm) <> ''
    GROUP BY s.skill_norm
    ORDER BY jumlah_lowongan DESC
    LIMIT 15
    """,
    tuple(params)
)

country_data = run_query(
    filtered_cte + """
    SELECT
        search_country AS negara,
        COUNT(*) AS jumlah_lowongan
    FROM filtered_jobs
    WHERE search_country IS NOT NULL
    GROUP BY search_country
    ORDER BY jumlah_lowongan DESC
    """,
    tuple(params)
)

job_type_data = run_query(
    filtered_cte + """
    SELECT
        job_type AS jenis_pekerjaan,
        COUNT(*) AS jumlah_lowongan
    FROM filtered_jobs
    WHERE job_type IS NOT NULL
    GROUP BY job_type
    ORDER BY jumlah_lowongan DESC
    """,
    tuple(params)
)

company_data = run_query(
    filtered_cte + """
    SELECT
        MIN(company) AS perusahaan,
        COUNT(*) AS jumlah_lowongan
    FROM filtered_jobs
    WHERE company_norm IS NOT NULL
      AND TRIM(company_norm) <> ''
    GROUP BY company_norm
    ORDER BY jumlah_lowongan DESC
    LIMIT 10
    """,
    tuple(params)
)

position_data = run_query(
    filtered_cte + """
    SELECT
        MIN(job_title) AS posisi,
        COUNT(*) AS jumlah_lowongan
    FROM filtered_jobs
    WHERE job_title_norm IS NOT NULL
      AND TRIM(job_title_norm) <> ''
    GROUP BY job_title_norm
    ORDER BY jumlah_lowongan DESC
    LIMIT 10
    """,
    tuple(params)
)


# ==========================================
# DASHBOARD TABS
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    "Overview",
    "Skills Analysis",
    "Company Analysis",
    "Job Characteristics"
])


# ==========================================
# TAB 1 - OVERVIEW
# ==========================================

with tab1:
    st.subheader("Geographic Distribution")

    col1, col2 = st.columns(2)

    with col1:
        if not country_data.empty:
            fig = px.bar(
                country_data,
                x="jumlah_lowongan",
                y="negara",
                orientation="h",
                title="Job Postings by Country",
                labels={
                    "jumlah_lowongan": "Job Postings",
                    "negara": "Country"
                },
                template="plotly_white"
            )

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"}
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No country data available for this filter.")

    with col2:
        if not job_type_data.empty:
            fig = px.pie(
                job_type_data,
                names="jenis_pekerjaan",
                values="jumlah_lowongan",
                hole=0.55,
                title="Employment Type Distribution",
                template="plotly_white"
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No employment type data available for this filter.")


# ==========================================
# TAB 2 - SKILLS ANALYSIS
# ==========================================

with tab2:
    st.subheader("Most Demanded Skills")

    if not top_skills.empty:
        fig = px.bar(
            top_skills.sort_values("jumlah_lowongan"),
            x="jumlah_lowongan",
            y="skill",
            orientation="h",
            title="Top 15 Skills by Job Demand",
            labels={
                "jumlah_lowongan": "Number of Job Postings",
                "skill": "Skill"
            },
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            top_skills,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No skill data available for this filter.")


# ==========================================
# TAB 3 - COMPANY ANALYSIS
# ==========================================

with tab3:
    st.subheader("Top Recruiting Companies")

    if not company_data.empty:
        fig = px.bar(
            company_data.sort_values("jumlah_lowongan"),
            x="jumlah_lowongan",
            y="perusahaan",
            orientation="h",
            title="Top 10 Companies by Job Postings",
            labels={
                "jumlah_lowongan": "Job Postings",
                "perusahaan": "Company"
            },
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            company_data,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No company data available for this filter.")


# ==========================================
# TAB 4 - JOB CHARACTERISTICS
# ==========================================

with tab4:
    st.subheader("Job Position Analysis")

    if not position_data.empty:
        fig = px.bar(
            position_data.sort_values("jumlah_lowongan"),
            x="jumlah_lowongan",
            y="posisi",
            orientation="h",
            title="Top 10 Job Positions",
            labels={
                "jumlah_lowongan": "Job Postings",
                "posisi": "Position"
            },
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            position_data,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No job position data available for this filter.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Job Market Analytics | "
    "Big Data Product Project | "
    "Powered by Streamlit, DuckDB, and Plotly"
)
