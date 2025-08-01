from flask import Flask, render_template, request
from utils import chatgpt

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('chatbot.html')

@app.route('/gpt-api', methods=['POST'])
def gpt_api():
    system_settings = request.json.get('system_settings')
    user_input = request.json.get('user_input')
    chunk = request.json.get('chunk')
    return chatgpt(user_input, system_settings, chunk)  

if __name__ == "__main__":
    app.run(debug=True)
