from flask import Flask, jsonify, render_template

app = Flask(__name__)  # uses ./templates and ./static by default

# Optional – keep if you still hit /getMyInfo
INFO = {
    "name": "Darlyn",
    "lastname": "Tavarez",
    "socialMedia": [
        {"linkedin": "jayrd01"},
        {"githubUser": "JayRD01"},
        {"dockerProfile": "https://app.docker.com/accounts/jayrd01"},
    ],
    "blog": "",
    "author": "",
}

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/getMyInfo")
def get_my_info():
    return jsonify(INFO)

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

if __name__ == "__main__":
    # avoid stale CSS/image during development
    app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0
    app.run(host="0.0.0.0", port=5000, debug=True)
