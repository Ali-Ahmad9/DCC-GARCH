from os.path import join, split, abspath
import pandas as pd
import os


def get_data():
    notebook_path = abspath(__file__)
    data_path = join(split(split(notebook_path)[0])[0], 'Data')
    data_path = join(data_path, 'COVID-1', 'intraday')
    data_files = [join(data_path, f) for f in os.listdir(data_path) if f.endswith('.xlsx')]
    tickers = {split(f)[1].split('.')[0].split('-')[0]: f for f in data_files}
    index = pd.read_excel(tickers['Crude Oil'], index_col=0).index
    df = pd.DataFrame(index=index)
    for key, data_file in tickers.items():
        _df = pd.read_excel(data_file, index_col=0)
        df = pd.merge(df, _df, how='inner', on=['Date'])
    df = df.iloc[::-1].copy()
    return df