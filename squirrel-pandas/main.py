import pandas as pd

data = pd.DataFrame(pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv"))
data.fillna(value={"Primary Fur Color": "Unknown"}, inplace=True)
colors = data['Primary Fur Color'].unique()

counts = []
for color in colors:
    count = len(data[data["Primary Fur Color"]==color])
    counts.append(count)
color_data = list(zip(colors, counts))
color_df = pd.DataFrame(color_data, columns=["Primary Fur Color", "Count"])
color_df.sort_values("Count", ascending=False, inplace=True)

print(f"\n{color_df}\n")
color_df.to_csv("squirrel_count.csv")