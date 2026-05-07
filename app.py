from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Welcome to DevOps CI/CD Project 🚀</h1>

    <p>
    This is Experiment 1:
    Jenkins pipeline pulls code from GitHub
    and builds a Docker image.
    </p>

    <p>Status: Successfully created Docker image. ✅</p>
    """

app.run(host='0.0.0.0', port=5000)