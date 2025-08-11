import gradio as gr
import pandas as pd
from main import query_dataset
import os
import requests
from store_data import process_file
from query_openrouter import get_pandas_code

def main_fn(path, question):
    df = pd.read_csv(path)
    result, code = query_dataset(question, df)
    return code, result

iface = gr.Interface(
    fn = main_fn,
    inputs = ['text', 'text'],
    outputs = ['text', 'text'],
)

iface.launch()