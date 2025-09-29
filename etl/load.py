import yaml
from sqlalchemy import create_engine
import pandas as pd


def load(df,config_path):
    print("Loading data into the database...")
    with open(config_path) as f:
        config = yaml.safe_load(f)
        
    db = config["database"]
    conn_str = f"{db['dialect']}:///{db['dbname']}"
    engine = create_engine(conn_str)
    df.to_sql("sales_cleaned", engine, if_exists="replace", index=False)
    print("Data loaded successfully.")
    