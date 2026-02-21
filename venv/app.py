from flask import Flask, jsonify
import json
import random

app = Flask(__name__)

@app.route('/hello/info', methods=['GET'])
def hello_info():
    return jsonify({
        "message": "Hello, this is a simple API endpoint.",
        "status": "success"
    })

with open('data/characters.json') as file:
    characters_data = json.load(file)

@app.route('/random-characters', methods=['GET'])
def random_characters():
    character = random.choice(characters_data)
    return jsonify(character)


if __name__ == '__main__':
    app.run(debug=True)