import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sample_log.csv")
plt.plot(df["timestamp"], df["battery_v"]) #plt.plot(x, y)
plt.title("Battery Voltage During Test Run")
plt.xlabel("Time")
plt.ylabel("Voltage (V)")
plt.xticks(rotation = 48)
plt.tight_layout() 
plt.axhline(y=11.5, color = "red", linestyle = "--")
plt.axhline(y=14.8, color = "red", linestyle = "--")
uv = df[ (df["battery_v"] < 11.5)  ]
ov = df[ (df["battery_v"] > 14.8)  ]

plt.scatter(uv["timestamp"], uv["battery_v"], color = "red", zorder = 3, s = 80, label = "undervoltage") #s = (size of the dots)
plt.scatter(ov["timestamp"], ov["battery_v"], color = "red", zorder = 3, s = 80, label = "overvoltage") #s = (size of the dots)
plt.legend() # keeps the label for the red dots on the chart
plt.savefig("battery_v.png",dpi=150) #dpi = dots per inch, higher number = better quality
#plt.show() #shows the chart in a window