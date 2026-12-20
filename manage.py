# -*- coding: utf-8 -*-

from application import create_app
from application.extensions import db
from flask_migrate import Migrate

app = create_app('default')

migrate = Migrate(app, db)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
