import pandas as pd
import psycopg2

# map pandas types to postgres types ---
def map_dtype(dtype):
    if pd.api.types.is_integer_dtype(dtype):
        return "INTEGER"
    elif pd.api.types.is_float_dtype(dtype):
        return "FLOAT"
    elif pd.api.types.is_bool_dtype(dtype):
        return "BOOLEAN"
    elif pd.api.types.is_datetime64_any_dtype(dtype):
        return "TIMESTAMP"
    else:
        return "TEXT"

# generate schema ---
def get_schema(df):
    columns = []
    for col, dtype in zip(df.columns, df.dtypes):
        coltype = map_dtype(dtype)
        columns.append(f'"{col}" {coltype}')
    cols_sql = ", ".join(columns)
    return cols_sql

# create table SQL ---
def generate_create_table_sql(df, table_name):
    cols_sql = get_schema(df)
    return f'CREATE TABLE IF NOT EXISTS "{table_name}" ({cols_sql});'

# PG_HOST = "your-project.supabase.co"
# PG_PORT = 5432
# PG_USER = "your-db-user"
# PG_PASSWORD = "your-db-password"
# PG_DATABASE = "postgres"

# # --- Create table in Supabase using psycopg2 ---
# def create_table_in_supabase(df, table_name):
#     sql = generate_create_table_sql(df, table_name)
#     conn = psycopg2.connect(
#         host=PG_HOST,
#         dbname=PG_DATABASE,
#         user=PG_USER,
#         password=PG_PASSWORD,
#         port=PG_PORT,
#         sslmode="require"
#     )
#     cur = conn.cursor()
#     cur.execute(sql)
#     conn.commit()
#     cur.close()
#     conn.close()


# --- Insert data using Supabase Python client ---
def insert_data(df, table_name):
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
    df.columns = [sanitize_identifier(col) for col in df.columns]  # match table cols
    data = df.to_dict(orient="records")
    batch_size = 500  # Insert in chunks if large

    for i in range(0, len(data), batch_size):
        batch = data[i:i+batch_size]
        res = supabase.table(table_name).insert(batch).execute()
        if res.status_code >= 300:
            print(f"Insert failed: {res}")
        else:
            print(f"Inserted {len(batch)} rows")

if __name__ == '__main__':
    CSV_PATH = r'C:\Users\SAMHITHA\Documents\nl query\Titanic-Dataset.csv'
    df = pd.read_csv(CSV_PATH)
    create_table_query = generate_create_table_sql(df, 'titanic')
    schema = get_schema(df)
    # schema = [{"name": col, "dtype": str(dtype)} for col, dtype in df.dtypes.items()]
    print(schema)
    print(create_table_query)