from dash import Dash, Output, Input
import dash_bootstrap_components as dbc

from pages.role_explorer import layout

from components.cards import metric_card
from components.charts import (
    role_experience_chart,
    role_companies_chart,
    role_cities_chart,
    role_skills_chart
)

from utils import (
    get_role_dropdown,
    role_summary,
    role_experience,
    role_companies,
    role_cities,
    role_skills
)

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.FLATLY]
)

app.title = "Role Explorer"

app.layout = dbc.Container(
    layout,
    fluid=True
)


@app.callback(
    Output("role-dropdown", "options"),
    Output("role-dropdown", "value"),
    Input("role-dropdown", "id")
)
def load_roles(_):

    df = get_role_dropdown()

    options = [
        {"label": role, "value": role}
        for role in df["clean_title"]
    ]

    return options, df["clean_title"].iloc[0]


@app.callback(
    [
        Output("role-total-jobs-card", "children"),
        Output("role-average-salary-card", "children"),
        Output("role-companies-card", "children"),

        Output("role-experience-chart", "figure"),
        Output("role-companies-chart", "figure"),
        Output("role-cities-chart", "figure"),
        Output("role-skills-chart", "figure"),
    ],
    Input("role-dropdown", "value")
)

def update_role(role):

    summary = role_summary(role).iloc[0]

    experience = role_experience(role)

    companies = role_companies(role)

    cities = role_cities(role)

    skills = role_skills(role)

    avg_salary = summary["avg_salary"]

    if avg_salary is None:
        avg_salary = 0

    return (

        metric_card(
            "Total Openings",
            f"{int(summary['total_jobs']):,}"
        ),

        metric_card(
            "Average Salary",
            f"₹{avg_salary/100000:.1f} L"
        ),

        metric_card(
            "Hiring Companies",
            f"{int(summary['companies']):,}"
        ),

        role_experience_chart(experience),

        role_companies_chart(companies),

        role_cities_chart(cities),

        role_skills_chart(skills)

    )


if __name__ == "__main__":
    app.run(debug=True)