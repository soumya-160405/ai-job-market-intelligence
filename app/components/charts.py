import plotly.express as px


# =====================================================
# DASHBOARD
# =====================================================

def roles_chart(df):

    fig = px.bar(
        df,
        x="job_count",
        y="clean_title",
        orientation="h",
        color="job_count",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        title="Top Hiring Roles",
        template="plotly_white",
        height=420,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Job Count",
        yaxis_title=""
    )

    fig.update_yaxes(categoryorder="total ascending")

    return fig


def cities_chart(df):

    fig = px.bar(
        df,
        x="job_count",
        y="clean_location",
        orientation="h",
        color="job_count",
        color_continuous_scale="Greens"
    )

    fig.update_layout(
        title="Top Hiring Cities",
        template="plotly_white",
        height=420,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Job Count",
        yaxis_title=""
    )

    fig.update_yaxes(categoryorder="total ascending")

    return fig


def salary_chart(df):

    df = df.copy()

    df = df.dropna(subset=["avg_salary"])
    df = df[df["avg_salary"] > 0]

    if len(df) > 0:
        upper = df["avg_salary"].quantile(0.99)
        df = df[df["avg_salary"] <= upper]

    df["avg_salary"] = df["avg_salary"] / 100000

    fig = px.histogram(
        df,
        x="avg_salary",
        nbins=35,
        color_discrete_sequence=["#2563EB"]
    )

    fig.update_layout(
        title="Salary Distribution",
        template="plotly_white",
        height=420,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Average Salary (₹ Lakhs)",
        yaxis_title="Number of Jobs",
        bargap=0.05
    )

    return fig


# =====================================================
# SALARY INTELLIGENCE
# =====================================================

def highest_paying_roles(df):

    df = (
        df.groupby("clean_title", as_index=False)["avg_salary"]
        .mean()
        .sort_values("avg_salary", ascending=False)
        .head(10)
    )

    df["avg_salary"] = df["avg_salary"] / 100000

    fig = px.bar(
        df,
        x="avg_salary",
        y="clean_title",
        orientation="h",
        color="avg_salary",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        title="Highest Paying Roles",
        template="plotly_white",
        height=420,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Average Salary (₹ Lakhs)",
        yaxis_title=""
    )

    fig.update_yaxes(categoryorder="total ascending")

    return fig


def highest_paying_cities(df):

    df = (
        df.groupby("clean_location", as_index=False)["avg_salary"]
        .mean()
        .sort_values("avg_salary", ascending=False)
        .head(10)
    )

    df["avg_salary"] = df["avg_salary"] / 100000

    fig = px.bar(
        df,
        x="avg_salary",
        y="clean_location",
        orientation="h",
        color="avg_salary",
        color_continuous_scale="Greens"
    )

    fig.update_layout(
        title="Highest Paying Cities",
        template="plotly_white",
        height=420,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Average Salary (₹ Lakhs)",
        yaxis_title=""
    )

    fig.update_yaxes(categoryorder="total ascending")

    return fig


def salary_distribution_chart(df):

    df = df.copy()

    df = df.dropna(subset=["avg_salary"])
    df = df[df["avg_salary"] > 0]

    if len(df) > 0:
        upper = df["avg_salary"].quantile(0.99)
        df = df[df["avg_salary"] <= upper]

    df["avg_salary"] = df["avg_salary"] / 100000

    fig = px.histogram(
        df,
        x="avg_salary",
        nbins=35,
        color_discrete_sequence=["#2563EB"]
    )

    fig.update_layout(
        title="Salary Distribution",
        template="plotly_white",
        height=420,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Average Salary (₹ Lakhs)",
        yaxis_title="Jobs",
        bargap=0.05
    )

    return fig


def salary_vs_experience(df):

    df = (
        df.groupby("experience_level", as_index=False)["avg_salary"]
        .mean()
        .sort_values("avg_salary")
    )

    df["avg_salary"] = df["avg_salary"] / 100000

    fig = px.bar(
        df,
        x="experience_level",
        y="avg_salary",
        color="avg_salary",
        color_continuous_scale="Purples"
    )

    fig.update_layout(
        title="Average Salary by Experience",
        template="plotly_white",
        height=420,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Experience Level",
        yaxis_title="Average Salary (₹ Lakhs)"
    )

    return fig

# =====================================================
# ROLE EXPLORER
# =====================================================

def role_experience_chart(df):

    fig = px.bar(
        df,
        x="experience_level",
        y="job_count",
        color="job_count",
        color_continuous_scale="Purples"
    )

    fig.update_layout(
        title="Experience Distribution",
        template="plotly_white",
        height=420,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Experience Level",
        yaxis_title="Jobs"
    )

    return fig


def role_companies_chart(df):

    fig = px.bar(
        df,
        x="job_count",
        y="companyName",
        orientation="h",
        color="job_count",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        title="Top Hiring Companies",
        template="plotly_white",
        height=420,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Job Count",
        yaxis_title=""
    )

    fig.update_yaxes(categoryorder="total ascending")

    return fig


def role_cities_chart(df):

    fig = px.bar(
        df,
        x="job_count",
        y="clean_location",
        orientation="h",
        color="job_count",
        color_continuous_scale="Greens"
    )

    fig.update_layout(
        title="Top Hiring Cities",
        template="plotly_white",
        height=420,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Job Count",
        yaxis_title=""
    )

    fig.update_yaxes(categoryorder="total ascending")

    return fig


def role_skills_chart(df):

    fig = px.bar(
        df,
        x="skill_count",
        y="skill_clean",
        orientation="h",
        color="skill_count",
        color_continuous_scale="Oranges"
    )

    fig.update_layout(
        title="Top Required Skills",
        template="plotly_white",
        height=450,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Frequency",
        yaxis_title=""
    )

    fig.update_yaxes(categoryorder="total ascending")

    return fig