from flask import Flask, render_template, request, jsonify
import json
from geopy.distance import geodesic

# Flask app create
app = Flask(__name__)

# Load post office database
with open('data/post_offices.json') as f:
    post_offices = json.load(f)

# Home page route
@app.route('/')
def home():
    return render_template('index.html')

# Find nearest post office route
@app.route('/find', methods=['POST'])
def find_post_office():

    # User input (written pincode)
    written_pincode = request.form['pincode']

    # Sample user location (Delhi)
    user_location = (28.6139, 77.2090)

    nearest_list = []

    # Distance calculation (AI logic)
    for po in post_offices:
        po_location = (po['lat'], po['lon'])
        distance = geodesic(user_location, po_location).km

        nearest_list.append({
            "name": po['name'],
            "pincode": po['pincode'],
            "distance": round(distance, 2)
        })

    # Sort by distance
    nearest_list = sorted(nearest_list, key=lambda x: x['distance'])

    # Pincode mismatch check
    mismatch = not any(po['pincode'] == written_pincode for po in post_offices)

    return jsonify({
        "mismatch": mismatch,
        "recommended": nearest_list[:3]
    })

# Run server
if __name__ == '__main__':
    app.run(debug=True)
