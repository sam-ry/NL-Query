import os
import shutil
import pandas as pd
from store_data import process_file
from query_openrouter import get_pandas_code
# from db_supabase import create_table_on_supabase, insert_data
# from supabase import create_client

# query the dataset
def query_dataset(question, df):
    # schema of the dataset
    schema = [{"name": col, "dtype": str(dtype)} for col, dtype in df.dtypes.items()]
    
    # get pandas code from llm ----- +_+
    code = get_pandas_code(question, schema)
    code = code.replace('`','')
    print(f'query: {code}')

    # execute query on dataset ----- +_+
    # exec(code, global vars, local vars)
    local_vars = {"df": df}
    result = eval(code, {}, local_vars)
    # supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
    # table_name = create_table_on_supabase(csv_path)
    # insert_data(df, table_name)

    return result, code

if __name__=='__main__':
    # file_path = input('enter file path: ')
    file_path = r'C:\Users\SAMHITHA\Documents\nl query\Titanic-Dataset.csv'
    # dataset_path = process_file(file_path)
    dataset_path = r'C:\Users\SAMHITHA\Documents\nl query\data store\data_set'

    df = pd.read_csv(dataset_path)
    print(df.head(3))
    question = input('enter a question: ')
    # question = "How many female and male passengers are there?"

    print(question)
    result = query_dataset(question, df)
    print(result)