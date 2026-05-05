from flask import Flask
from dotenv import load_dotenv
from markupsafe import escape
import os

load_dotenv()

app = Flask(__name__)

@app.route("/hello/<string:name>")
def hello(name):
    from_name = os.getenv("FROM_NAME")
    return f"<h1>Hello {escape(name)} from {escape(from_name)}</h1>"