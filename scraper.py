import pandas as pd
import os

data_path = os.path.dirname(__file__) + "/data.xlsx"

df = pd.read_excel(data_path)

print(df['Part Number'])