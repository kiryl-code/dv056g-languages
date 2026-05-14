# pip install flask
# python3 app.py
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def get_user():
    user = {'id': 1, 'name': 'Chevy Chase'}
    return jsonify(user)

if __name__ == '__main__':
    app.run(port=8000)