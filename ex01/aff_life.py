import matplotlib.pyplot as plt
from load_csv import load_csv


if __name__ == "__main__":
    """
    Generate and save a life expectancy plot
    for the United Arab Emirates using CSV data.
    """
    try:
        uae = load_csv("../assets/life_expectancy_years.csv")

        # filter the dataframe for United Arab Emirates
        uae = uae[
            uae["country"] == "United Arab Emirates"
        ].drop(columns="country")

        uae = uae.T
        # prepare columns
        uae = uae.reset_index()
        uae.columns = ["year", "life_expectancy"]
        uae["year"] = uae["year"].astype(int)

        plot = uae.plot(
            x="year",
            y="life_expectancy",
            title="UAE Life Expectancy Projections",
            legend=True
        )

        year_ticks = range(uae["year"].min(), uae["year"].max(), 40)
        plot.set_xticks(year_ticks)
        plot.set_xlabel("Year")
        plot.set_ylabel("Life expectancy")

        plt.show()
    except Exception as e:
        print(e)
