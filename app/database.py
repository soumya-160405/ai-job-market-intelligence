from sqlalchemy import create_engine
from urllib.parse import quote_plus
import pandas as pd

USERNAME = "root"
PASSWORD = quote_plus("soumya@16")
HOST = "localhost"
PORT = "3306"
DATABASE = "ai_job_market"

engine = create_engine(
    f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
)

def run_query(query):
    return pd.read_sql(query, engine)