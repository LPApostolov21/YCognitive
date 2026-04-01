from flask import Flask, render_template, request, session, jsonify
import yaml
from config import Config
from bot import get_bot_response

app = Flask(__name__)
app.secret_key = Config.SECRET_KEY


def load_ui_config(lang: str) -> dict:
    with open(Config.CITY_DATA_FILE, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    ui = data.get("ui", {}).get(lang, data.get("ui", {}).get("en", {}))
    city = data["city"]

    return {
        "city_name": city["name"],
        "bot_name": data["identity"]["bot_name"],
        "lang": lang,
        "ui": ui,
    }


@app.route("/")
def index():
    lang = session.get("lang", Config.DEFAULT_LANGUAGE)
    session.setdefault("history", [])
    return render_template("index.html", **load_ui_config(lang))


@app.route("/language", methods=["POST"])
def set_language():
    lang = request.json.get("lang", "en")
    if lang not in ("en", "bg"):
        return jsonify({"error": "Invalid language"}), 400
    session["lang"] = lang
    session["history"] = []  # reset conversation on language switch
    return jsonify({"status": "ok", "lang": lang})


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()
    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    lang = session.get("lang", Config.DEFAULT_LANGUAGE)
    history: list = session.get("history", [])
    history.append({"role": "user", "content": user_message})

    try:
        reply = get_bot_response(history, lang)
    except Exception as e:
        app.logger.error("Bot error: %s", e)
        return jsonify({"error": "Something went wrong. Please try again."}), 500

    history.append({"role": "assistant", "content": reply})
    session["history"] = history[-20:]

    return jsonify({"reply": reply})


@app.route("/reset", methods=["POST"])
def reset():
    session.pop("history", None)
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=Config.DEBUG)
