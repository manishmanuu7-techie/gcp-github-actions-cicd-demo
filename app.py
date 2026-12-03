from flask import Flask, jsonify
import os

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>GCP CI/CD Demo</title>
        </head>
        <body style="font-family: Arial; text-align: center; padding: 50px;">
            <h1>Hello from Google Cloud!</h1>
            <h2>GitHub Actions CI/CD Pipeline Demo</h2>
            <p>Application successfully deployed using GitHub Actions.</p>
            <p>Platform: Google Cloud Run</p>
            <p>Container: Docker</p>
            <p>Version: {}</p>
        </body>
    </html>
    """.format(APP_VERSION)


@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "application": "gcp-github-actions-cicd-demo",
        "version": APP_VERSION
    }), 200


@app.route("/version")
def version():
    return jsonify({
        "version": APP_VERSION
    }), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
