from dash import Dash, Output
import dash_bootstrap_components as dbc

from pages.salary import layout
from components.cards import metric_card
from components.charts import (
    salary_distribution_chart,
    highest_paying_roles,
    highest_paying_cities,
    salary_vs_experience
)

from utils import salary_data

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.FLATLY]
)

app.title = "Salary Intelligence"

app.layout = dbc.Container(
    layout,
    fluid=True
)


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
    []
)

def load_salary_page():

    df = salary_data()

    highest_salary = df["avg_salary"].max()
    average_salary = df["avg_salary"].mean()
    median_salary = df["avg_salary"].median()
    total_salary_jobs = len(df)

    return (

        metric_card(
            "Highest Salary",
            f"₹{highest_salary / 100000:.1f} L"
        ),

        metric_card(
            "Average Salary",
            f"₹{average_salary / 100000:.1f} L"
        ),

        metric_card(
            "Median Salary",
            f"₹{median_salary / 100000:.1f} L"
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


if __name__ == "__main__":
    app.run(debug=True)