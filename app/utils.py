from database import run_query


# =====================================================
# WHERE CLAUSE
# =====================================================

def build_where_clause(location="ALL", experience="ALL", role="ALL", company=""):

    where = []

    if location != "ALL":
        where.append(f"clean_location = '{location}'")

    if experience != "ALL":
        where.append(f"experience_level = '{experience}'")

    if role != "ALL":
        where.append(f"clean_title = '{role}'")

    if company.strip():
        where.append(f"companyName LIKE '%{company}%'")

    if where:
        return "WHERE " + " AND ".join(where)

    return ""


# =====================================================
# KPI
# =====================================================

def get_dashboard_metrics(
    location="ALL",
    experience="ALL",
    role="ALL",
    company=""
):

    where_clause = build_where_clause(
        location,
        experience,
        role,
        company
    )

    total_jobs = run_query(f"""
        SELECT COUNT(*) AS total
        FROM jobs_clean
        {where_clause}
    """).iloc[0]["total"]

    total_companies = run_query(f"""
        SELECT COUNT(DISTINCT companyName) AS total
        FROM jobs_clean
        {where_clause}
    """).iloc[0]["total"]

    total_cities = run_query(f"""
        SELECT COUNT(DISTINCT clean_location) AS total
        FROM jobs_clean
        {where_clause}
    """).iloc[0]["total"]

    total_skills = run_query("""
        SELECT COUNT(DISTINCT skill_clean) AS total
        FROM skills
    """).iloc[0]["total"]

    return (
        total_jobs,
        total_companies,
        total_cities,
        total_skills
    )


# =====================================================
# CHARTS
# =====================================================

def top_roles(
    location="ALL",
    experience="ALL",
    role="ALL",
    company=""
):

    where_clause = build_where_clause(
        location,
        experience,
        role,
        company
    )

    return run_query(f"""
        SELECT
            clean_title,
            COUNT(*) AS job_count
        FROM jobs_clean
        {where_clause}
        GROUP BY clean_title
        ORDER BY job_count DESC
        LIMIT 10
    """)


def top_cities(
    location="ALL",
    experience="ALL",
    role="ALL",
    company=""
):

    where_clause = build_where_clause(
        location,
        experience,
        role,
        company
    )

    return run_query(f"""
        SELECT
            clean_location,
            COUNT(*) AS job_count
        FROM jobs_clean
        {where_clause}
        GROUP BY clean_location
        ORDER BY job_count DESC
        LIMIT 10
    """)


def salary_distribution(
    location="ALL",
    experience="ALL",
    role="ALL",
    company=""
):

    where_clause = build_where_clause(
        location,
        experience,
        role,
        company
    )

    if where_clause:
        where_clause += " AND avg_salary IS NOT NULL"
    else:
        where_clause = "WHERE avg_salary IS NOT NULL"

    return run_query(f"""
        SELECT
            avg_salary
        FROM jobs_clean
        {where_clause}
    """)


# =====================================================
# FILTER DROPDOWNS
# =====================================================

def get_locations():

    return run_query("""
        SELECT DISTINCT clean_location
        FROM jobs_clean
        WHERE clean_location IS NOT NULL
        ORDER BY clean_location
    """)


def get_roles():

    return run_query("""
        SELECT DISTINCT clean_title
        FROM jobs_clean
        WHERE clean_title IS NOT NULL
        ORDER BY clean_title
    """)


def get_experience():

    return run_query("""
        SELECT DISTINCT experience_level
        FROM jobs_clean
        WHERE experience_level IS NOT NULL
        ORDER BY experience_level
    """)


# =====================================================
# SALARY PAGE
# =====================================================

def salary_data(
    location="ALL",
    experience="ALL",
    role="ALL",
    company=""
):

    where_clause = build_where_clause(
        location,
        experience,
        role,
        company
    )

    if where_clause:
        where_clause += " AND avg_salary IS NOT NULL"
    else:
        where_clause = "WHERE avg_salary IS NOT NULL"

    return run_query(f"""
        SELECT
            companyName,
            clean_title,
            clean_location,
            experience_level,
            avg_salary
        FROM salary_jobs
        {where_clause}
    """)

# =====================================================
# ROLE EXPLORER
# =====================================================

def get_role_dropdown():

    return run_query("""
        SELECT DISTINCT clean_title
        FROM jobs_clean
        ORDER BY clean_title
    """)


def role_summary(role):

    return run_query(f"""
        SELECT
            COUNT(*) AS total_jobs,
            ROUND(AVG(avg_salary),0) AS avg_salary,
            COUNT(DISTINCT companyName) AS companies
        FROM jobs_clean
        WHERE clean_title = '{role}'
    """)


def role_experience(role):

    return run_query(f"""
        SELECT
            experience_level,
            COUNT(*) AS job_count
        FROM jobs_clean
        WHERE clean_title = '{role}'
        GROUP BY experience_level
        ORDER BY job_count DESC
    """)


def role_companies(role):

    return run_query(f"""
        SELECT
            companyName,
            COUNT(*) AS job_count
        FROM jobs_clean
        WHERE clean_title = '{role}'
        GROUP BY companyName
        ORDER BY job_count DESC
        LIMIT 10
    """)


def role_cities(role):

    return run_query(f"""
        SELECT
            clean_location,
            COUNT(*) AS job_count
        FROM jobs_clean
        WHERE clean_title = '{role}'
        GROUP BY clean_location
        ORDER BY job_count DESC
        LIMIT 10
    """)


def role_skills(role):

    return run_query(f"""
        SELECT
            s.skill_clean,
            COUNT(*) AS skill_count
        FROM skills s
        JOIN jobs_clean j
            ON s.jobId = j.jobId
        WHERE j.clean_title = '{role}'
        GROUP BY s.skill_clean
        ORDER BY skill_count DESC
        LIMIT 15
    """)