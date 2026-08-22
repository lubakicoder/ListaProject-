from dotenv import load_dotenv
import os


load_dotenv()
class Config:
    SECRECT_KEY=os.getenv('SECRET_KEY')
    DB=os.getenv('DB')