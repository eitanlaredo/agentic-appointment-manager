from flask import Flask

app = Flask(__name__)

@app.route("/", methods=["GET"])
def hello():
    print("RECEIVED A REQUEST")
    return "hello world", 200

if __name__ == "__main__":
    app.run(debug=True, port=5001)