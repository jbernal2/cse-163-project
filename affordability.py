'''
Justin Bernal
CSE 163
This file creates graphs of affordable, semi-affordable, and unaffordable housing
in Seattle and NYC over time.
'''

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from eda import clean, create_nyc_data

def measure_affordability(s_data: pd.DataFrame, n_data: pd.DataFrame,
                          threshold: float, ylabel: str, file_label: str,
                          flag: bool) -> None:
    '''
    This function takes in a threshold to determine which houses should be counted
    as a percentage of the whole. Affordable = 60%, semi-affordable = 200%. The
    boolean 'flag' is used to calculate unaffordable housing.
    '''
    if flag == True:
        seattle_data = s_data[s_data['SALE PRICE'] <= (threshold * s_data['WAGE'])]
        nyc_data = n_data[n_data['SALE PRICE'] <= (threshold * n_data['WAGE'])]
    else:
        seattle_data = s_data[s_data['SALE PRICE'] > (2 * s_data['WAGE'])]
        nyc_data = n_data[n_data['SALE PRICE'] > (2 * n_data['WAGE'])]
    nyc_affordable_count = nyc_data.groupby('SALE YEAR')['SALE PRICE'].count()
    nyc_total_count = n_data.groupby('SALE YEAR')['SALE PRICE'].count()
    nyc_percent_affordable = (nyc_affordable_count / nyc_total_count).to_frame()
    seattle_affordable_count = seattle_data.groupby('SALE YEAR')['SALE PRICE'].count()
    seattle_total_count = s_data.groupby('SALE YEAR')['SALE PRICE'].count()
    seattle_percent_affordable = (seattle_affordable_count / seattle_total_count).to_frame()
    seattle_percent_affordable = seattle_percent_affordable.fillna(0)
    nyc_percent_affordable = nyc_percent_affordable.fillna(0)
    nyc_percent_affordable['CITY'] = 'New York'
    seattle_percent_affordable['CITY'] = 'Seattle'
    total_affordable = pd.concat([seattle_percent_affordable, nyc_percent_affordable])
    total_affordable = total_affordable.fillna(0)
    sns.catplot(data=total_affordable, x='SALE YEAR', y='SALE PRICE', hue='CITY', kind='bar')
    plt.xticks(rotation=-45)
    plt.xlabel('Year')
    plt.ylabel(ylabel)
    plt.savefig(f'{file_label}.png')


def main():
    seattle_data = pd.read_csv('seattle_housing_data.csv')
    columns = ['Year', 'Price per Square Foot', 'Nominal Price']
    invalids = ['$0 ', '0', 0, '-']
    nyc_data = create_nyc_data()
    cleaned_seattle = clean(seattle_data, columns, invalids)
    columns = ['SALE PRICE', 'LAND SQUARE FEET', 'SALE DATE']
    cleaned_nyc = clean(nyc_data, columns, invalids)

    seattle_wages = pd.read_csv('seattle_wage.csv')
    seattle_wages['Date'] = seattle_wages['Date'].str[-4:].astype(int)
    seattle_wages.columns = ['SALE YEAR', 'WAGE']
    nyc_wages = pd.read_csv('nyc_wage.csv')
    nyc_wages['Date'] = nyc_wages['Date'].str[-4:].astype(int)
    nyc_wages.columns = ['SALE YEAR', 'WAGE']

    cleaned_seattle.columns = ['SALE YEAR', 'COST PER SQUARE FOOT', 'SALE PRICE']
    cleaned_nyc['SALE YEAR'] = cleaned_nyc['SALE DATE'].str[-4:].astype(int)
    cleaned_nyc['SALE PRICE'] = cleaned_nyc['SALE PRICE'].str.replace({'$': '', ',': '', ' ': ''})
    columns = ['SALE PRICE', 'LAND SQUARE FEET', 'SALE YEAR']
    cleaned_nyc = clean(cleaned_nyc, columns, invalids)
    cleaned_nyc['SALE PRICE'] = pd.to_numeric(cleaned_nyc['SALE PRICE'], downcast='integer')

    seattle_data = pd.merge(cleaned_seattle, seattle_wages, on='SALE YEAR')
    nyc_data = pd.merge(cleaned_nyc, nyc_wages, on='SALE YEAR')

    measure_affordability(seattle_data, nyc_data, 0.6, '% of Affordable Housing', 'affordable', True)
    measure_affordability(seattle_data, nyc_data, 2, '% of Semi-Affordable Housing', 'semi_affordable', True)
    measure_affordability(seattle_data, nyc_data, 100, '% of Unaffordable Housing', 'unaffordable', False)

if __name__ == "__main__":
    main()