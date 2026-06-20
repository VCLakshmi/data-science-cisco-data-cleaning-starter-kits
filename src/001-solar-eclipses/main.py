import pandas as pd


df = pd.read_csv("data/raw/solar-eclipses.csv")
print("Dataset containing solar eclipse:")
print(df)

print(df.info())

solar_eclipse_duration = df.dropna()
print("\n\nSolar eclipse with duration in seconds: ")

solar_eclipse_duration[["duration_mins", "duration_secs"]] = \
    solar_eclipse_duration["duration"].str.replace("s", "").str.split("m", expand=True).astype(int)

solar_eclipse_duration["duration_total_seconds"] = solar_eclipse_duration["duration_mins"] * 60 + solar_eclipse_duration["duration_secs"]
print(solar_eclipse_duration)

# longest solar eclipse
longest_solar_eclipse = solar_eclipse_duration.query("duration_total_seconds == duration_total_seconds.max()")
print("\nLongest solar eclipse occured on:")
print(longest_solar_eclipse)

total_eclipse = solar_eclipse_duration.query("eclipse_type == 'Total'")
print("\ntotal eclipse:")
print(total_eclipse)

longest_total_eclipse = total_eclipse.query("duration_total_seconds == duration_total_seconds.max()")
print("\nLongest Total eclipse occured on:")
print(longest_total_eclipse)


# average duration of total solar eclipses
average_duration_of_total_solar_eclipses = solar_eclipse_duration["duration_total_seconds"].mean()
print("\n\nAverage duration of total solar eclipse: ")
print(average_duration_of_total_solar_eclipses)


# Next 10 solar eclipses
solar_eclipse_duration["date_formatted"] = pd.to_datetime(solar_eclipse_duration["date"], format="mixed")
today = pd.Timestamp.today().normalize()
next_solar_eclipse = solar_eclipse_duration[solar_eclipse_duration["date_formatted"] > today].sort_values('date_formatted').head(10)
print(next_solar_eclipse)