from app import create_app

#  create flask app 
flask_app = create_app()

# configure celery instance imported from app
from app import celery