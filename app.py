from flask import Flask, jsonify

app = Flask(__name__)


def add(a, b):
    """Fonction métier simple, facile à tester."""
    return a - b


@app.route("/")
def home():
    return jsonify({"message": "Hello CI/CD !"})


@app.route("/add/<int:a>/<int:b>")
def add_route(a, b):
    return jsonify({"result": add(a, b)})


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    # 0.0.0.0 = écouter sur toutes les interfaces (indispensable dans Docker)
    app.run(host="0.0.0.0", port=5000)