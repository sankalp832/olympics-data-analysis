import pandas as pd

def preprocess():
    df = pd.read_csv('dataset/athlete_events.csv')
    region_df = pd.read_csv('dataset/noc_regions.csv')

    df = df.merge(region_df, on='NOC', how='left')
    df.drop_duplicates(inplace=True)

    # keep only medal winners
    df = df[df['Medal'].notna()]

    return df