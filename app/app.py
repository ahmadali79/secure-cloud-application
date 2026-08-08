from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Secure Cloud Application is running!"
@app.route("/health")
def health():
    return {"Status":"Healthy"}
@app.route("/greet")
def greet():
	name  = request.args.get("name","")

	if not name:
		return {"error": "Name is Required"},400
	if len(name)>50:
		return {"error": "Name is too Long "}, 400
	return {"message": f"Hello, {name}!"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
