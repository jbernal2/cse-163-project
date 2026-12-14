'''
Justin Bernal
CSE 163 Project EDA
Contains functions that work with housing, wage, and homelessness data from Seattle
and New York City. Creates visualizations and prints important data analysis points.
'''

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

def create_nyc_data() -> pd.DataFrame:
    '''
    Combines all 65 .csv files into one DataFrame of NYC housing prices
    '''
    sample_df = pd.read_csv('nyc_housing_data/2003_bronx.csv')
    columns = sample_df.columns
    nyc_filenames = []
    boroughs = ['bronx', 'brooklyn', 'manhattan', 'queens', 'statenisland']
    for year in range(2003, 2016):
        filename_base = f'nyc_housing_data/{year}_'
        for borough in boroughs:
            filename = filename_base + borough
            nyc_filenames.append(f'{filename}.csv')
    nyc_dataframes = []
    for filename in nyc_filenames:
        df = pd.read_csv(filename, dtype=str)
        df.columns = columns #standardizes column names between datasets
        nyc_dataframes.append(df)
    nyc_data = pd.concat(nyc_dataframes, ignore_index=True)
    return nyc_data


def clean(df: pd.DataFrame, columns: list[str], invalids: list) -> pd.DataFrame:
    '''
    Given a DataFrame, checks specified columns for 'invalid' values as well as
    dropping any nan values
    '''
    df = df[columns]
    df.dropna()
    for column in columns:
        for invalid in invalids:
            df = df[df[column] != invalid]
    return df


def return_sizes(df: pd.DataFrame) -> tuple:
    '''
    Returns the size of the DataFrame in the form (rows, columns)
    '''
    columns = len(df.columns)
    rows = df.shape[0]
    return rows, columns


def create_visuals(df: pd.DataFrame, xcolumn: str, ycolumn: str,
                   x_label: str, y_label: str, filename: str, hue = None) -> None:
    '''
    Given a DataFrame and two columns, creates a line plot and a
    bar plot and saves them as .png files
    '''
    sns.catplot(data=df, x=xcolumn, y=ycolumn, kind='bar', hue=hue)
    plt.legend
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.xticks(rotation=-45)
    plt.savefig(f'{filename}_bar.png')

    sns.relplot(data=df, x=xcolumn, y=ycolumn, kind='line', hue=hue)
    plt.legend
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.savefig(f'{filename}_line.png')


def main():
    nyc_data = create_nyc_data()
    print(return_sizes(nyc_data))
    columns = ['SALE PRICE', 'LAND SQUARE FEET', 'SALE DATE']
    invalids = ['$0 ', '0', 0, '-']
    cleaned_nyc = clean(nyc_data, columns, invalids)
    print(return_sizes(cleaned_nyc))
    seattle_data = pd.read_csv('seattle_housing_data.csv')
    print(return_sizes(seattle_data))
    columns = ['Year', 'Price per Square Foot', 'Nominal Price']
    cleaned_seattle = clean(seattle_data, columns, invalids)
    print(return_sizes(cleaned_seattle))
    seattle_wage = pd.read_csv('seattle_wage.csv')
    print(return_sizes(seattle_wage))
    nyc_wage = pd.read_csv('nyc_wage.csv')
    print(return_sizes(nyc_wage))

    cleaned_seattle.columns = ['SALE YEAR', 'COST PER SQUARE FOOT', 'SALE PRICE']
    cleaned_nyc['SALE YEAR'] = cleaned_nyc['SALE DATE'].str[-4:].astype(int)
    cleaned_nyc['SALE PRICE'] = cleaned_nyc['SALE PRICE'].str.replace({'$': '', ',': '', ' ': ''})
    columns = ['SALE PRICE', 'LAND SQUARE FEET', 'SALE YEAR']
    cleaned_nyc = clean(cleaned_nyc, columns, invalids)
    cleaned_nyc['SALE PRICE'] = pd.to_numeric(cleaned_nyc['SALE PRICE'], downcast='integer')
    cleaned_nyc['LAND SQUARE FEET'] = cleaned_nyc['LAND SQUARE FEET'].str.replace({',': ''})
    cleaned_nyc['LAND SQUARE FEET'] = pd.to_numeric(cleaned_nyc['LAND SQUARE FEET'], downcast='integer')
    cleaned_nyc['COST PER SQUARE FOOT'] = cleaned_nyc['SALE PRICE'] / cleaned_nyc['LAND SQUARE FEET']

    nyc_nom_price = cleaned_nyc.groupby('SALE YEAR')['SALE PRICE'].mean().astype(int).to_frame()
    seattle_nom_price = cleaned_seattle.groupby('SALE YEAR')['SALE PRICE'].mean().astype(int).to_frame()
    nyc_sqft_price = cleaned_nyc.groupby('SALE YEAR')['COST PER SQUARE FOOT'].mean().astype(int).to_frame()
    seattle_sqft_price = cleaned_seattle.groupby('SALE YEAR')['COST PER SQUARE FOOT'].mean().astype(int).to_frame()
    nyc_nom_price['CITY'] = 'New York'
    nyc_sqft_price['CITY'] = 'New York'
    seattle_nom_price['CITY'] = 'Seattle'
    seattle_sqft_price['CITY'] = 'Seattle'
    nom_price_combined = pd.concat([nyc_nom_price, seattle_nom_price])
    sqft_price_combined = pd.concat([nyc_sqft_price, seattle_sqft_price])
    create_visuals(nom_price_combined, 'SALE YEAR', 'SALE PRICE', 'Year',
                   'Nominal Price', 'nominal_prices', 'CITY')
    create_visuals(sqft_price_combined, 'SALE YEAR', 'COST PER SQUARE FOOT',
                   'Year', 'Price per Square Foot', 'per_sqft_prices', 'CITY')

    seattle_homeless = pd.DataFrame({'Year': list(range(2006, 2026)),
                                 'Population': [7910, 7902, 8501, 8952, 9022,
                                                8972, 8899, 9106, 8949, 10122,
                                                10730, 11643, 12112, 11199, 11751,
                                                np.nan, 13368, 14149, 16868, 16936]})
    seattle_homeless.dropna()
    create_visuals(seattle_homeless, 'Year', 'Population', 'Year', 'Homeless Population', 'seattle_homeless')


if __name__ == "__main__":
    main()
