from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from settings import Config

app = Flask(__name__, instance_relative_config=True)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)


from . import models          
from . import views           
from . import error_handlers  
from . import cli_commands    