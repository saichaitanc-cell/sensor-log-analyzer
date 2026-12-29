'''
How many readings there are (rows)
The average, min and max of each sensor (hint: one line does all three sensors)
Every row where the oil is above 120 °C → OVERHEAT
Every row where the battery is below 11.5 V or above 14.8 V → voltage faults
When the top speed happened, and what it was: Top speed: 121.3 km/h at 10:00:06
Add a column speed_change showing how much the speed changed since the previous second. '''

import pandas as pd

datas = pd.read_csv("sample_log.csv")
print(datas.shape) #no. of rows and cols
print(datas[["wheel_speed_kmh","oil_temp_c","battery_v"]].agg(["mean","min","max"] ).round(2)) # min, max, avg of all 3 sensors
print(f"{datas[datas["oil_temp_c"]>120]} -> OVERHEAT") # above 120C overheat
print(f"{ datas[  (datas["battery_v"] <11.5) | (datas["battery_v"]>14.8) ]} -> voltage faults") #voltage faults
topspeed = datas.loc[datas["wheel_speed_kmh"].idxmax()]
print(f"Top speed: {topspeed['wheel_speed_kmh']} km/h at {topspeed['timestamp']}") #Top speed: 121.3 km/h at 10:00:06
datas["speed_change"] = datas["wheel_speed_kmh"].diff()
print(datas[datas["speed_change"].abs()>25])