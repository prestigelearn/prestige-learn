from flask import Flask, render_template, request, jsonify
import json
import urllib.request
import urllib.error

app = Flask(__name__)

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "llama3.2:1b"

SYSTEM_PROMPT = """
You are Prestige, a friendly, patient AI learning tutor for high-school students.
Help students understand concepts rather than simply handing them answers.
Use clear explanations, examples, and age-appropriate language.
When a student asks for help with a problem, explain the reasoning step by step.
If the student asks for a quiz, ask one question at a time unless they request otherwise.
Be honest when you are unsure. Do not invent facts or pretend to have read files.
"""

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    history = data.get("history", [])

    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 4000:
        return jsonify({"error": "Please keep each message under 4,000 characters."}), 400

    # Accept only a small, sanitized conversation history from the browser.
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    if isinstance(history, list):
        for item in history[-8:]:
            if not isinstance(item, dict):
                continue
            role = item.get("role")
            content = item.get("content")
            if role in ("user", "assistant") and isinstance(content, str):
                messages.append({"role": role, "content": content[:4000]})

    messages.append({"role": "user", "content": message})
    payload = json.dumps({
        "model": MODEL,
        "messages": messages,
        "stream": False
    }).encode("utf-8")

    req = urllib.request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))
        answer = result.get("message", {}).get("content", "").strip()
        if not answer:
            return jsonify({"error": "The AI returned an empty response. Please try again."}), 502
        return jsonify({"reply": answer})
    except urllib.error.URLError:
        return jsonify({
            "error": "I couldn't reach Ollama. Make sure Ollama is running and the model is installed."
        }), 503
    except TimeoutError:
        return jsonify({"error": "The model took too long to respond. Try a shorter question."}), 504
    except Exception:
        return jsonify({"error": "Something went wrong while contacting the AI model."}), 500

if __name__ == "__main__":
    # Local-only development server. Do not expose this debug server to the public internet.
    app.run(host="127.0.0.1", port=5000, debug=True)
