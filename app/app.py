from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Secure Cloud Application is running!"
@app.route("/health")
def health():
    return {"Status":"Healthy"}
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
