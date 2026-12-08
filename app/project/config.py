import os
from dotenv import load_dotenv


load_dotenv("/cursi/app/project/.env", override=True)

REDIS_HOST = os.getenv('HOST')
REDIS_PORT = os.environ.get('PORT')
REDIS_USERNAME = os.environ.get('USERNAME')
REDIS_PASSWORD = os.environ.get('PASSWORD')