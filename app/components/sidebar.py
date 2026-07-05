import dash_bootstrap_components as dbc
from dash import html


def create_sidebar():

    menu = [
        ("📊 Dashboard", "/"),
        ("💰 Salary Intelligence", "/salary"),
        ("👨‍💻 Role Explorer", "/roles"),
    ]

    return html.Div(

        [

            html.H3(
                "AI Job Market",
                className="fw-bold mb-1",
                style={
                    "color": "#111827",
                    "fontSize": "28px"
                }
            ),

            html.P(
                "Career Intelligence Platform",
                className="text-muted mb-4",
                style={"fontSize": "14px"}
            ),

            dbc.Nav(

                [

                    dbc.NavLink(

                        text,

                        href=link,

                        active="exact",

                        style={
                            "padding": "14px",
                            "borderRadius": "12px",
                            "marginBottom": "8px",
                            "fontWeight": "500",
                            "fontSize": "16px"
                        }

                    )

                    for text, link in menu

                ],

                vertical=True,
                pills=True

            )

        ],

        style={
            "padding": "30px"
        }

    )