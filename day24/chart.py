import pandas as pd
import matplotlib.pyplot as plt

datas = pd.read_csv("sample_log.csv")

plt.plot(datas["timestamp"], datas["oil_temp_c"]) #plt.plot(x, y)
plt.title("Oil Temperature During Test Run")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation = 45)
plt.tight_layout() #makes sure the tilted labels aren't cut off at the edge.
plt.axhline(y=120, color = "red", linestyle = "--")
OHs = datas[datas["oil_temp_c"] > 120]
plt.scatter(OHs["timestamp"], OHs["oil_temp_c"], color = "red", zorder = 3, s = 80, label = "Overheat") #s = (size of the dots)
plt.legend() # keeps the label for the red dots on the chart
plt.savefig("oil_temp.png",dpi=150) #dpi = dots per inch, higher number = better quality
#plt.show() #shows the chart in a window