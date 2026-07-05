from dash import Dash, html, dcc, Output, Input, State
import dash
import dash_bootstrap_components as dbc

from pages.dashboard import layout as dashboard_layout
from pages.salary import layout as salary_layout
from pages.role_explorer import layout as role_layout
from components.sidebar import create_sidebar
from components.cards import metric_card
from components.charts import (
    roles_chart,
    cities_chart,
    salary_chart,
    salary_distribution_chart,
    highest_paying_roles,
    highest_paying_cities,
    salary_vs_experience,
    role_experience_chart,
    role_companies_chart,
    role_cities_chart,
    role_skills_chart,
)

from utils import (
    get_dashboard_metrics,
    top_roles,
    top_cities,
    salary_distribution,
    salary_data,
    get_role_dropdown,
    role_summary,
    role_experience,
    role_companies,
    role_cities,
    role_skills,
)

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.FLATLY],
    suppress_callback_exceptions=True
)

app.title = "AI Job Market Intelligence"

app.layout = dbc.Container(

    [

        dbc.Row(

            [

                dbc.Col(
                    create_sidebar(),
                    width=2,
                    className="vh-100 p-3 bg-light"
                ),

                dbc.Col(

                    [

                        dcc.Location(
                            id="url",
                            refresh=False
                        ),

                        html.Div(
                            id="page-content",
                            children=dashboard_layout
                        )

                    ],

                    width=10,
                    className="p-4"

                )

            ],

            className="g-0"

        )

    ],

    fluid=True

)

@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname")
)
def display_page(pathname):

    if pathname == "/salary":
        return salary_layout

    elif pathname == "/roles":
        return role_layout

    return dashboard_layout

# =====================================================
# DASHBOARD CALLBACK
# =====================================================

@app.callback(
    [
        Output("total-jobs-card", "children"),
        Output("companies-card", "children"),
        Output("cities-card", "children"),
        Output("skills-card", "children"),
        Output("roles-chart", "figure"),
        Output("cities-chart", "figure"),
        Output("salary-chart", "figure"),
    ],
    [
        Input("apply-filters", "n_clicks"),
        Input("location-filter", "value"),
        Input("experience-filter", "value"),
        Input("role-filter", "value"),
        Input("company-filter", "value"),
    ]
)

def update_dashboard(
    n_clicks,
    location,
    experience,
    role,
    company
):

    company = company or ""

    jobs, companies, cities, skills = get_dashboard_metrics(
        location,
        experience,
        role,
        company
    )

    roles_df = top_roles(
        location,
        experience,
        role,
        company
    )

    cities_df = top_cities(
        location,
        experience,
        role,
        company
    )

    salary_df = salary_distribution(
        location,
        experience,
        role,
        company
    )

    return (

        metric_card(
            "Total Jobs",
            f"{jobs:,}"
        ),

        metric_card(
            "Companies",
            f"{companies:,}"
        ),

        metric_card(
            "Cities",
            f"{cities:,}"
        ),

        metric_card(
            "Skills",
            f"{skills:,}"
        ),

        roles_chart(roles_df),

        cities_chart(cities_df),

        salary_chart(salary_df)

    )

# =====================================================
# SALARY CALLBACK
# =====================================================

@app.callback(
    [
        Output("highest-salary-card", "children"),
        Output("average-salary-card", "children"),
        Output("median-salary-card", "children"),
        Output("salary-jobs-card", "children"),
        Output("salary-distribution-chart", "figure"),
        Output("highest-paying-roles-chart", "figure"),
        Output("highest-paying-cities-chart", "figure"),
        Output("salary-vs-experience-chart", "figure"),
    ],
    Input("url", "pathname")
)
def load_salary_page(pathname):

    if pathname != "/salary":
        raise dash.exceptions.PreventUpdate

    df = salary_data()

    highest_salary = df["avg_salary"].max()
    average_salary = df["avg_salary"].mean()
    median_salary = df["avg_salary"].median()
    total_salary_jobs = len(df)

    return (

        metric_card(
            "Highest Salary",
            f"₹{highest_salary/100000:.1f} L"
        ),

        metric_card(
            "Average Salary",
            f"₹{average_salary/100000:.1f} L"
        ),

        metric_card(
            "Median Salary",
            f"₹{median_salary/100000:.1f} L"
        ),

        metric_card(
            "Jobs with Salary",
            f"{total_salary_jobs:,}"
        ),

        salary_distribution_chart(df),

        highest_paying_roles(df),

        highest_paying_cities(df),

        salary_vs_experience(df)

    )

@app.callback(
    Output("role-dropdown", "options"),
    Output("role-dropdown", "value"),
    Input("url", "pathname")
)
def load_roles(pathname):

    if pathname != "/roles":
        raise dash.exceptions.PreventUpdate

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
        salary_text = "N/A"
    else:
        salary_text = f"₹{avg_salary/100000:.1f} L"

    return (

        metric_card(
            "Total Openings",
            f"{int(summary['total_jobs']):,}"
        ),

        metric_card(
            "Average Salary",
            salary_text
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

server = app.server

if __name__ == "__main__":
    app.run(debug=True)