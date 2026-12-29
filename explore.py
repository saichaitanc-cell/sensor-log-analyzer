import pandas

df = pandas.read_csv("sample_log.csv")
#print(df)
#print(df.head(3))
#print(df.shape)
#print(df.columns)
#print(df.describe())
#temps = df["oil_temp_c"]
#print(temps.max())
#print(temps.mean())

#Several columns:
#print(df[["timestamp","oil_temp_c","battery_v"]])

#Filter rows (like Excel's filter button):
#hot = df[df["oil_temp_c"]>120]
#print(hot)

#Two conditions:
#faults = df[ (df["battery_v"] < 11.8)    |   (df["battery_v"] > 14.8)  ]
#print(faults)

#Add a calculated column:
#df["oil_temp_f"] = df["oil_temp_c"] * 9 / 5 + 32

# A status column using a condition:
#df["overheat"] = df["oil_temp_c"] > 120
#print(df[["timestamp", "oil_temp_c", "overheat"]])

#Sorting:
print(df.sort_values("oil_temp_c",ascending=False).head(3))

#Finding when the maximum happened:
#idxmax() gives the row number of the largest value, and df.loc[...] fetches that whole row.
hottest = df.loc[df["oil_temp_c"].idxmax()]
print(f"Hottest: {hottest['oil_temp_c']} C at {hottest['timestamp']}")