# app.py → Offline Streaming Chatbot + instant typing
# Model: llama3.2:3b (fast & smart)
# Run once: ollama pull llama3.2:3b

from flask import Flask, request, Response, render_template
import requests
import json

app = Flask(__name__, template_folder="templates")
OLLAMA_URL = "http://localhost:11434/api/chat"

@app.route("/")
def home():
    return render_template("index_m.html")

@app.route("/chat", methods=["POST"])
def chat():
    messages = request.json["messages"]
    print("Incoming Message:", messages)
    payload = {
        "model": "llama3.2:3b",    # ← change only if you pulled a different one
        "messages": messages,
        "stream": True
    }
    print("Payload Sent to Ollama:", payload) 
    def generate():
        with requests.post(OLLAMA_URL, json=payload, stream=True, timeout=120) as r:
            for line in r.iter_lines():
                if line:
                    data = json.loads(line)
                    token = data.get("message", {}).get("content", "")
                    if token:
                        yield token

    return Response(generate(), mimetype='text/plain')

if __name__ == "__main__":
    print("Offline Streaming Chatbot → http://127.0.0.1:5000")
    app.run(port=5000, debug=True)