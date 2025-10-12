import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

from load_csv import load_csv

if __name__ == "__main__":
    income_per_gdb = load_csv("../assets/income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    income_per_gdb = load_csv("../assets/income_per_person_gdppercapita_ppp_inflation_adjusted.csv")

    # --------------------------------- old code --------------------------------- #
    countries=['France']
    data = data[data["country"].isin(countries)].set_index("country").T

    data.index = data.index.astype(int)

    data = data.replace({'k': '*1e3', 'M': '*1e6', 'B': '*1e9'}, regex=True)
    data = data.map(lambda x: pd.eval(x) if isinstance(x, str) else x)

    plot = data.plot(
        title="Population Projections",
        xlabel="Year",
        ylabel="Population",
        legend=True
    )

    plot.legend(title=None)
    plot.set_xticks(range(data.index.min(), data.index.max(), 40))
    plot.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x/1e6:.0f}M"))
    plot.yaxis.set_major_locator(MultipleLocator(20e6))

    plt.show() 