from flask import Flask, render_template, request, jsonify
import requests
import time

app = Flask(__name__)

# In-memory "database" to keep things simple and container-friendly
MONITORED_SITES = [
    {"url": "https://www.google.com", "name": "Google"},
    {"url": "https://www.github.com", "name": "GitHub"}
]

def check_site_status(url):
    try:
        start_time = time.time()
        response = requests.get(url, timeout=5)
        latency = round((time.time() - start_time) * 1000) # in ms
        return {
            "status": "UP" if response.status_code == 200 else "DOWN",
            "code": response.status_code,
            "latency": f"{latency}ms"
        }
    except requests.RequestException:
        return {"status": "DOWN", "code": "N/A", "latency": "N/A"}

@app.route('/')
def index():
    results = []
    for site in MONITORED_SITES:
        status_data = check_site_status(site['url'])
        results.append({**site, **status_data})
    return render_template('index.html', sites=results)

@app.route('/api/add', methods=['POST'])
def add_site():
    data = request.get_json()
    url = data.get('url')
    name = data.get('name')
    
    if not url or not name:
        return jsonify({"error": "Missing data"}), 400
        
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    MONITORED_SITES.append({"url": url, "name": name})
    return jsonify({"message": "Site added successfully!"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)