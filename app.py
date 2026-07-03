from flask import Flask, render_template, request, jsonify
from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

app = Flask(__name__)

chatbot = ChatBot("AcademicBot")
trainer = ListTrainer(chatbot)

trainer.train([
    "Hi", "Hello!",
    "What courses do you offer?", "We offer courses in CS, Maths, Physics, and more.",
    "How do I apply?", "You can apply on our university portal.",
    "When is the deadline?", "Application deadline is June 30th.",
    "Where is the library?", "It's near the admin block, open 8am–10pm.",
])

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    response = chatbot.get_response(user_input)
    return jsonify({"reply": str(response)})

if __name__ == "__main__":
    app.run(debug=True)
