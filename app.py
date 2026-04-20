from flask import Flask, render_template, request
import re

app = Flask(__name__)

def smart_improve(text, mode):
    text = text.strip().lower()

    # Fix common contractions
    contractions = {
        "dont": "don't",
        "cant": "can't",
        "wont": "won't",
        "im": "I'm",
        "i am": "I am",
        "i": "I"
    }

    for k, v in contractions.items():
        text = re.sub(r'\b' + k + r'\b', v, text)

    # Fix spacing
    text = re.sub(r'\s+', ' ', text)

    # Split into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]

    # Capitalize sentences
    sentences = [s.capitalize() for s in sentences]

    result = ". ".join(sentences)

    if not result.endswith("."):
        result += "."

    # Slight tone refinement (subtle)
    if mode == "professional":
        result = result.replace("like", "").replace("very", "").strip()

    elif mode == "formal":
        result = result.replace("bro", "").strip()

    elif mode == "casual":
        result = result + " 😄"

    return result


@app.route("/", methods=["GET", "POST"])
def home():
    output = ""
    selected_tool = "improver"

    if request.method == "POST":
        user_input = request.form["text"]
        mode = request.form.get("mode")
        selected_tool = request.form.get("tool")

        if selected_tool == "improver":
            output = smart_improve(user_input, mode)

        elif selected_tool == "title":
            output = f"{user_input.title()} That Will Blow Your Mind!"

        elif selected_tool == "bio":
            output = f"Passionate about {user_input}, building meaningful things."

    return render_template("index.html", output=output, selected_tool=selected_tool)


if __name__ == "__main__":
    app.run(debug=True)