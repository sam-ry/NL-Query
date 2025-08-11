SUPABASE_URL = 'https://hoekprdllnmquvlvbdit.supabase.co'
SUPABASE_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImhvZWtwcmRsbG5tcXV2bHZiZGl0Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTIyMTA1MDQsImV4cCI6MjA2Nzc4NjUwNH0.uzZly3XsZ4ClYXKljt6CczW2J_hnW-OwMTieynPJb3E'

import os
import pandas as pd
from supabase import create_client
from create_table import generate_create_table_sql

# url = os.environ.get("SUPABASE_URL")
# key = os.environ.get("SUPABASE_KEY")
url = SUPABASE_URL
key = SUPABASE_KEY

def create_table_on_supabase(CSV_PATH):
    table_name = CSV_PATH.split('\\')[-1]
    # print(table_title)
    df = pd.read_csv(CSV_PATH)
    sql = generate_create_table_sql(df, table_name)
    print(sql)

    # create table using Supabase function (execute_create_table on supabase) ---
    try:
        response = supabase.rpc("execute_create_table", {"sql": sql}).execute()
        print(f"Table '{table_name}' created successfully.")
    except Exception as e:
        print("Error during table creation:", e)
    return table_name

# insert data using Supabase Python client ---
def insert_data(df, table_name):
    df = df.replace({pd.NA: None, pd.NaT: None, float('nan'): None, float('inf'): None, float('-inf'): None})
    df = df.where(pd.notnull(df), None)

    data = df.to_dict(orient="records")
    batch_size = 500  # Insert in chunks if large

    for i in range(0, len(data), batch_size):
        batch = data[i:i + batch_size]
        try:
            res = supabase.table(table_name).insert(batch).execute()
            print(f"Inserted {len(batch)} rows.")
        except Exception as e:
            print(f"Insert failed for batch {i}-{i+batch_size}: {e}")

if __name__ == '__main__':
    # CSV_PATH = r'C:\Users\SAMHITHA\Documents\nl query\Titanic-Dataset.csv'
    CSV_PATH = r'C:\Users\SAMHITHA\Documents\nl query\synthetic_early_blight_data.csv'
    df = pd.read_csv(CSV_PATH)
    supabase = create_client(url, key)

    table_name = create_table_on_supabase(CSV_PATH)
    insert_data(df, table_name)
    query = f"SELECT \"Is there a yellow halo around the spots?\" FROM \"{table_name}\" WHERE \"Early_Blight\" = 0"
    print(query)
    response = supabase.rpc("execute_select_query", {"sql": query}).execute()
    print(response.data)