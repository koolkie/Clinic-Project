import numpy as np
import pandas as pd
import folium as f
import matplotlib as m
from geopy.geocoders import Nominatim
import time
from folium.plugins import HeatMap
import os



Ldata = pd.read_excel("location_data.xlsx")
print(Ldata["lat"].isna().sum())
print(Ldata["lat"].count())
locationData = Ldata[Ldata["lat"].notna()]
#locationData["Appointment Provider"] = locationData["Appointment Provider"].astype('category')
#Labels = ("OCT","OPTOS","VF","DF","DG","FF",)



m = f.Map(location=[locationData['lat'].mean(), locationData['lon'].mean()], zoom_start=7,tiles="CartoDB positron")

f.TileLayer(
    tiles="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    attr="© OpenStreetMap contributors"
).add_to(m)


heat_data = locationData[['lat', 'lon']].values.tolist()


HeatMap(heat_data, radius=15, blur=20).add_to(m)
testM = f.Map(location=[49.2827, -123.1207], zoom_start=13)
""""""
#for coords in locationData[['lat', 'lon']].head(10).values.tolist():
    #f.Marker(
    #    location=coords,  # now it's a single [lat, lon]
    #    popup=coords,
    #    tooltip="Click for info",
    #    icon=f.Icon(color="blue", icon="info-sign")
    #).add_to(testM)

#saving the map
if os.path.exists("heatmap.html"):
    os.remove("heatmap.html")
m.save("heatmap.html")
#testM.save("testmap.html")