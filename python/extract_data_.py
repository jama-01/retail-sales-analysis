import os
import pandas as pd
from sqlalchemy import create_engine, text
from pathlib import Path
import logging
from dotenv import load_dotenv


logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

load_dotenv()

# connexion to database sql
server = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
database = os.getenv("DB_NAME")

engine = create_engine(
    f'postgresql://{username}:{password}@{server}:{port}/online_retail')

sql_data = {

}

# diffrente path to sql files
BASE_DIR = Path(__file__).resolve().parent.parent
path_sql_analysis = BASE_DIR / "sql" / "analysis"
output_path = BASE_DIR / "data" / "processed"
path_sql_setup = BASE_DIR / "sql" / "setup"
output_path.mkdir(exist_ok=True)

# execute the create view/table
for file in path_sql_setup.glob('*.sql'):
    try:
        query = file.read_text(encoding='utf-8')
        with engine.connect() as conn:
            conn.execute(text(query))
            conn.commit()
        logging.info(f"SETUP exécuté : {file.name}")
    except Exception as e:
        logging.error(f"erreur for {file.name} : {e}")


# take query sql and turn it into pandas dataframe
def run_query(file):
    try:
        query = file.read_text(encoding="utf-8")
        df = pd.read_sql(query, engine)
        logging.info(f"SETUP exécuté : {file.name}")
        return df
    except Exception as e:
        logging.error(f"erreur for {file.name} : {e}")


# run data frame for files in select path and create a csv of that dataframe
for file in path_sql_analysis.glob('*.sql'):
    name = file.stem
    df = run_query(file)
    if df is not None:
        sql_data[name] = df
        df.to_csv(output_path / f"{name}.csv", index=False)
        logging.info(f"Processed: {name}")
