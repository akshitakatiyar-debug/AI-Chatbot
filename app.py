from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_message = request.json.get("message")

        if not user_message:
            return jsonify({"reply": "Please type something!"})

        API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"

        headers = {
            "Content-Type": "application/json"
        }

        data = {
            "inputs": user_message
        }

        response = requests.post(API_URL, headers=headers, json=data)

        # 🔍 Debug info
        print("STATUS:", response.status_code)
        print("TEXT:", response.text)

        # ❌ If API fails
        if response.status_code != 200:
            return jsonify({"reply": "Server busy. Try again in few seconds."})

        result = response.json()

        # ✅ Safe extraction
        if isinstance(result, list) and len(result) > 0:
            reply = result[0].get("generated_text", "No response")
        else:
            reply = "Model is loading... try again in few seconds."

        return jsonify({"reply": reply})

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({"reply": "Error: Check internet or try again"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)