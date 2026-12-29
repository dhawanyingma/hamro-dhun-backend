import os

from dotenv import load_dotenv
from flasgger import Swagger
from flask import Flask
from flask_cors import CORS

from app.extensions import db, migrate

load_dotenv()
frontend_origin = os.getenv("FRONTEND_ORIGIN")
database_url = os.getenv("DATABASE_URL")

if not frontend_origin:
    raise RuntimeError("FRONTEND_ORIGIN environment variable is missing")

if not database_url:
    raise RuntimeError("DATABASE_URL environment variable is missing")

app = Flask(__name__)

cors = CORS()

cors.init_app(
    app,
    resources={r"^/songs(?:/.*)?$":{"origins":frontend_origin}},
    methods=["GET"],
    supports_credentials=False,
)

app.config["SWAGGER"] = {
    "title": "Hamro Dhun API",
    "uiversion": 3,
}

swagger = Swagger(app)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
db.init_app(app)
migrate.init_app(app, db)

from app.models.songs import Song
from app import routes