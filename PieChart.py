import pandas as pd


data = pd.read_excel("yearlyPTinfoCleanedANON.xlsx")
#print(data.head(10))
print(data[data["Appointment Provider"] == "Visual Fields, -"].sum)
print(data[data[data["Appointment Provider"] == ""]].sum)
