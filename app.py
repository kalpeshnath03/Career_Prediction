from flask import Flask
from controllers.career_controller import career_blueprint

app = Flask(__name__)

app.register_blueprint(career_blueprint)

if __name__ == "__main__":
    app.run(debug=True)