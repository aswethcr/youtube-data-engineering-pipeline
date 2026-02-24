import pandas as pd
import os

print("Starting cleaning script...")

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

raw_path = os.path.join(base_dir, "data/raw/USvideos.csv")
processed_path = os.path.join(base_dir, "data/processed/cleaned_youtube.csv")

print("Raw file path:", raw_path)

df = pd.read_csv(raw_path)

df = df.drop_duplicates()
df = df.fillna(0)

df['publish_time'] = pd.to_datetime(df['publish_time'])

df.to_csv(processed_path, index=False)

print("Data cleaned successfully!")
print("File saved at:", processed_path)