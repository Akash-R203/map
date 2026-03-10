from bokeh.io import show
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.plotting import figure
from bokeh.layouts import column
import pandas as pd
import folium
# Load your data, specifying a CSV file within the directory
data = pd.read_csv('/content/sample_data/california_housing_train.csv')

# Calculate mean latitude and longitude for map centering
map_center_latitude = data['latitude'].mean()
map_center_longitude = data['longitude'].mean()

# Create a Bokeh figure
p = figure(width=800, height=400, tools='pan,wheel_zoom,reset')
# Create a ColumnDataSource to hold data
source = ColumnDataSource(data)
# Add circle markers to the figure
p.scatter(x='longitude', y='latitude', size=10, source=source, color='orange') # Adjusted to use scatter
# Create a hover tool for mouse rollover effect
hover = HoverTool()
hover.tooltips = [("Median House Value", "@median_house_value"), ("Latitude", "@latitude"), ("Longitude", "@longitude")] # Adjusted column names
p.add_tools(hover)
# Display the Bokeh plot
layout = column(p)
show(layout)
# Create a map centered at a specific location using calculated means
m = folium.Map(location=[map_center_latitude, map_center_longitude], zoom_start=10)
# Add markers for your data points
for index, row in data.iterrows():
    folium.Marker(
        location=[row['latitude'], row['longitude']], # Adjusted column names
        popup=row['median_house_value'],  # Display additional info on mouse click, adjusted column name
    ).add_to(m)
# Save the map to an HTML file
m.save('map.html')