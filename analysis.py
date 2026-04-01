import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("covid-19-death.csv", sep=",", encoding="latin1")

print(df.head())
print(df.columns)

# Rename columns (para facilidad)
df = df.rename(columns={
    "Entity": "country",
    "Day": "date",
    "New deaths (per 1M)": "deaths_per_million"
})

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Filter countries
countries = ["Colombia", "United States", "India"]
df = df[df["country"].isin(countries)]

# Remove missing values
df = df.dropna()
df["rolling_avg"] = df.groupby("country")["deaths_per_million"].transform(lambda x: x.rolling(14).mean())
# Plot
for country in countries:
    country_df = df[df["country"] == country]
    plt.plot(country_df["date"], country_df["rolling_avg"], label=country)

plt.legend()
plt.title("Daily COVID-19 Deaths per Million")
plt.xlabel("Date")
plt.ylabel("Deaths per Million")

plt.savefig("covid_plot.png")
plt.show()