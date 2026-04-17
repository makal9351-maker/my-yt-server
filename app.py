from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

INVIDIOUS_INSTANCE = "https://yewtu.be/api/v1"

@app.route('/')
def home():
    return "<h1>7878M1 YouTube Server Active</h1><p>Search via /search?q=keyword</p>"

@app.route('/search')
def search():
    query = request.args.get('q')
    if not query: return {"error": "No query"}
    response = requests.get(f"{INVIDIOUS_INSTANCE}/search?q={query}")
    data = response.json()
    clean_results = [v for v in data if "shorts" not in v.get('title', '').lower()]
    return {"results": clean_results}

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
