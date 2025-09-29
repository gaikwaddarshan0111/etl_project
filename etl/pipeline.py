from etl.extract import extract_from_csv
from etl.transform import transform
from etl.load import load

def run_pipeline():
    file_path = "data/sales_data.csv"
    config_path = "config/db_config.yaml"
    
    
    df = extract_from_csv(file_path)
    df_transformed = transform(df)
    load(df_transformed, config_path)
    