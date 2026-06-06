from flask import Flask, render_template, request
import folium

app = Flask(__name__)

# Sample Data: Categorized locations in Hyderabad
LOCATIONS_DATA = [
    {"name": "HITEC City Cyber Towers", "lat": 17.4504, "lon": 78.3812, "category": "Tech Hub"},
    {"name": "Gachibowli DLF Cyber City", "lat": 17.4474, "lon": 78.3589, "category": "Tech Hub"},
    {"name": "Mindspace IT Park", "lat": 17.4402, "lon": 78.3743, "category": "Tech Hub"},
    {"name": "T-Hub (Phase 2)", "lat": 17.4486, "lon": 78.3571, "category": "Tech Hub"},
    {"name": "IKEA Hyderabad", "lat": 17.4344, "lon": 78.3753, "category": "Commercial"},
    {"name": "Inorbit Mall", "lat": 17.4334, "lon": 78.3868, "category": "Commercial"},
    {"name": "Sarat City Capital Mall", "lat": 17.4563, "lon": 78.3675, "category": "Commercial"},
    {"name": "Gachibowli Stadium", "lat": 17.4441, "lon": 78.3475, "category": "Commercial"}
]

@app.route('/')
def index():
    # 1. Initialize a map centered around Hyderabad coordinates
    map_center = [17.4447, 78.3748]
    mymap = folium.Map(location=map_center, zoom_start=13, control_scale=True)

    # 2. Create Feature Groups for Layer Control (Categorization)
    tech_group = folium.FeatureGroup(name="Tech Hubs")
    commercial_group = folium.FeatureGroup(name="Commercial Centers")

    # 3. Loop through data and plot markers dynamically
    for loc in LOCATIONS_DATA:
        # Create an interactive HTML pop-up for each marker
        popup_text = f"<b>{loc['name']}</b><br>Category: {loc['category']}"
        popup = folium.Popup(popup_text, max_width=300)
        
        # Assign colors based on category
        color = "blue" if loc["category"] == "Tech Hub" else "orange"
        
        marker = folium.Marker(
            location=[loc["lat"], loc["lon"]],
            popup=popup,
            icon=folium.Icon(color=color, icon="info-sign")
        )

        # Add marker to its respective layer group
        if loc["category"] == "Tech Hub":
            marker.add_to(tech_group)
        else:
            marker.add_to(commercial_group)

    # 4. Add layer groups and a toggle control panel to the map
    tech_group.add_to(mymap)
    commercial_group.add_to(mymap)
    folium.LayerControl().add_to(mymap)

    # 5. Extract the map's internal HTML components to embed cleanly in our web page
    map_html = mymap._repr_html_()

    return render_template('index.html', map_html=map_html)

if __name__ == '__main__':
    # Run the local development server
    app.run(debug=True, port=5000)