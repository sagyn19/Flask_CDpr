from flask import Flask

application = Flask(__name__)

@application.route('/')
def hello_world():
    return "Hello MLOps! This is deployed via AWS CodeBuild."

if __name__ == "__main__":
    application.run(port=5000, debug=True)