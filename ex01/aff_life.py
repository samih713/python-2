import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import seaborn as sns
import matplotlib.pyplot as plt
from load_csv import load_csv

sns.set_theme()

data = load_csv("../assets/life_expectancy_years.csv")
# filter the dataframe for United Arab Emirates
uae_data = data[data["country"] == "United Arab Emirates"]
# transpose the dataframe
uae_data_transposed = uae_data.T
# drop the first row (country name) and reset index to make years a column
uae_data_transposed = uae_data_transposed.drop("country").reset_index()
# rename columns appropriately
uae_data_transposed.columns = ["year", "life_expectancy"]

# plot title
title = "UAE life expectancy Projections"
