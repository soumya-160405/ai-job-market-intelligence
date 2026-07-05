import dash_bootstrap_components as dbc
from dash import html


def metric_card(title, value):

    return dbc.Card(

        dbc.CardBody(

            [

                html.P(
                    title,
                    className="text-secondary fw-semibold mb-2",
                    style={
                        "fontSize": "15px",
                        "letterSpacing": "0.3px"
                    }
                ),

                html.H2(
                    value,
                    className="fw-bold mb-0",
                    style={
                        "fontSize": "32px",
                        "color": "#111827",
                        "overflowWrap": "break-word",
                        "wordBreak": "break-word"
                    }
                )

            ]

        ),

        className="shadow-sm border-0 rounded-4",

        style={
            "backgroundColor": "white",
            "height": "135px",
            "padding": "12px"
        }

    )