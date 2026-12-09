from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Safety Image API Online"

@app.route("/health")
def health():
    return jsonify({
        "status": "ok"
    })

@app.route("/annotate", methods=["POST"])
def annotate():

    data = request.get_json()

    return jsonify({
        "status": "received",
        "dados_recebidos": data
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
