Two main files were used to create visualizations for this project. The first, eda.py,
was used in my EDA to gather data about the datasets themselves. Running it will print
several numbers to the terminal, which indicate the sizes and shapes of various
datasets. This file takes a while to run, since the data is large. However, once it is
complete, it should save the following files:
* nominal_prices_bar.png
* nominal_prices_line.png
* per_sqft_prices_bar.png
* per_sqft_prices_line.png
* seattle_homeless_bar.png
* seattle_homeless_line.png
These images are all used in the "Results and Visualizations" part of my report.

The file affordability.py was used to gather data about Seattle and New York City's
proportions of affordable, semi-affordable, and unaffordable housing. It should save
the following files:
* affordable.png
* semi_affordable.png
* unaffordable.png
These images are also present in the "Results and Visualizations" part of my report.

The file eda_test.ipynb is a testing file I used to get an idea of what the datasets
contained and how to use them effectively. I used it to test both .py files and also
experimented with how certain graphs would look.

The nyc_housing_data folder contains all 65 .csv files that were used for NYC housing
data. Alternatively, I have also created a .zip file for download convenience.

All that is necessary to reproduce my results is to download all the files in the repo,
unzip nyc_housing_data.zip into a folder called nyc_housing_data, and run eda.py and 
affordability.py. This should create the terminal outputs and images used in the report.
