import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

from load_csv import load_csv

if __name__ == "__main__":
    gdb = "../assets/income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    try:
        df_income_per_gdb = load_csv(gdb)
        df_life_expectancy = load_csv("../assets/life_expectancy_years.csv")

        income = df_income_per_gdb.set_index("country")
        life = df_life_expectancy.set_index("country")

        year_col = "1900"

        # Merge and clean
        merged = pd.concat(
            [income[year_col].rename("gdp"), life[year_col].rename("life")],
            axis=1, join="inner"
        ).dropna()

        # Plot
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.scatter(
            merged["gdp"],
            merged["life"],
            s=30,
            alpha=0.7,
            edgecolor="white",
            linewidth=0.5
            )
        ax.set_xscale("log")
        ax.set_xlabel("Gross domestic product")
        ax.set_ylabel("Life Expectancy")
        ax.set_title("1900")

        ax.xaxis.set_major_formatter(
            FuncFormatter(lambda x, _: f"${x/1e3:,.0f}k")
        )
        ax.yaxis.set_major_locator(MultipleLocator(5))

        plt.tight_layout()
        plt.show()
    except Exception as e:
        print(e)
