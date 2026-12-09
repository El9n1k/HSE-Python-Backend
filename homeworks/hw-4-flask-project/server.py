from flask import Flask
from flask import jsonify
from dotenv import dotenv_values
from flask import request
from controllers import operation

app = Flask(__name__)


@app.route("/")
def server_info():
    return "My server"

@app.route("/sum")
def runner():
    a = request.args.get('a', type=int)
    b = request.args.get('b', type=int)
    return jsonify({'sum': operation(a, b)})

@app.route("/author")
def author():
    author = {
        "name": "Nikita Andreev",
        "course": 2,
        "age": 18,
    }
    return jsonify(author)

def get_port() -> int:
    config = dotenv_values(".env")
    if "PORT" in config:
        return int(config["PORT"])
    return 5000

if __name__ == "__main__":
    app.run(debug=True, port=get_port())