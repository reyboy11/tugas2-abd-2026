
"""
Reusable DuckDB Query Module
LinkedIn Job Market Analytics
"""

def get_kpis(con):
    return con.execute("""
        SELECT
            (SELECT COUNT(*)
             FROM job_postings)
             AS total_job_postings,

            (SELECT COUNT(DISTINCT company_norm)
             FROM job_postings
             WHERE company_norm IS NOT NULL
             AND TRIM(company_norm) <> '')
             AS total_companies,

            (SELECT COUNT(DISTINCT search_country_norm)
             FROM job_postings
             WHERE search_country_norm IS NOT NULL
             AND TRIM(search_country_norm) <> '')
             AS total_countries,

            (SELECT COUNT(DISTINCT skill_norm)
             FROM job_skills
             WHERE skill_norm IS NOT NULL
             AND TRIM(skill_norm) <> '')
             AS total_unique_skills,

            (SELECT COUNT(*)
             FROM job_skills)
             AS total_skill_associations
    """).df()


def get_top_skills(con, limit=20):
    limit = max(1, min(int(limit), 100))

    return con.execute("""
        SELECT
            skill_norm AS skill,
            COUNT(DISTINCT job_link)
                AS jumlah_lowongan,

            ROUND(
                100.0 * COUNT(DISTINCT job_link)
                / (SELECT COUNT(*) FROM job_postings),
                2
            ) AS persentase_lowongan

        FROM job_skills

        WHERE skill_norm IS NOT NULL
          AND TRIM(skill_norm) <> ''

        GROUP BY skill_norm

        ORDER BY jumlah_lowongan DESC

        LIMIT ?
    """, [limit]).df()


def get_country_distribution(con):
    return con.execute("""
        SELECT
            COALESCE(search_country, 'Unknown')
                AS negara,
            COUNT(*) AS jumlah_lowongan

        FROM job_postings

        GROUP BY search_country

        ORDER BY jumlah_lowongan DESC
    """).df()


def get_job_type_distribution(con):
    return con.execute("""
        SELECT
            COALESCE(job_type, 'Unknown')
                AS jenis_pekerjaan,
            COUNT(*) AS jumlah_lowongan

        FROM job_postings

        GROUP BY job_type

        ORDER BY jumlah_lowongan DESC
    """).df()


def get_job_level_distribution(con):
    return con.execute("""
        SELECT
            COALESCE(job_level, 'Unknown')
                AS tingkat_pekerjaan,
            COUNT(*) AS jumlah_lowongan

        FROM job_postings

        GROUP BY job_level

        ORDER BY jumlah_lowongan DESC
    """).df()


def get_top_companies(con, limit=15):
    limit = max(1, min(int(limit), 100))

    return con.execute("""
        SELECT
            MIN(company) AS perusahaan,
            COUNT(*) AS jumlah_lowongan

        FROM job_postings

        WHERE company_norm IS NOT NULL
          AND TRIM(company_norm) <> ''

        GROUP BY company_norm

        ORDER BY jumlah_lowongan DESC

        LIMIT ?
    """, [limit]).df()


def get_top_positions(con, limit=15):
    limit = max(1, min(int(limit), 100))

    return con.execute("""
        SELECT
            MIN(job_title) AS posisi,
            COUNT(*) AS jumlah_lowongan

        FROM job_postings

        WHERE job_title_norm IS NOT NULL
          AND TRIM(job_title_norm) <> ''

        GROUP BY job_title_norm

        ORDER BY jumlah_lowongan DESC

        LIMIT ?
    """, [limit]).df()


def get_date_coverage(con):
    return con.execute("""
        SELECT
            MIN(first_seen) AS tanggal_awal,
            MAX(first_seen) AS tanggal_akhir,
            COUNT(*) AS total_lowongan

        FROM job_postings
    """).df()
