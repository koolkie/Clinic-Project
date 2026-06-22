import numpy as np
import pandas as pd
import folium as f
import matplotlib as m
from geopy.geocoders import Nominatim
import time
from folium.plugins import HeatMap

geolocator = Nominatim(user_agent="my_app") 

def get_lat_lon(address):
    try:
        location = geolocator.geocode(f"{address}, BC, Canada")
        print("work")
        time.sleep(1) 
        print("asleep")
        if location:
            return pd.Series([location.latitude, location.longitude])
        else:
            return pd.Series([None, None])
    except:
        return pd.Series([None, None])
    
data = pd.read_excel("yearlyPTinfoCleanedANON.xlsx")

data = pd.read_excel("yearlyPTinfoCleanedANON.xlsx")
print(get_lat_lon("1514 Bowser Ave"))
data[['lat', 'lon']] = data["Address"].apply(get_lat_lon)
data.to_excel("Location_data.xlsx", index = False)