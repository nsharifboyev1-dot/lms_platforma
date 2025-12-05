# config.py

import os

class Config:
    # Render.com Environment Variables or local default
    SECRET_KEY = os.environ.get('SECRET_KEY', 'bu_juda_maxfiy_va_murakkab_kalit') 
    
    # PostgreSQL ulanish manzili. Render avtomatik ravishda environment variable beradi.
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///app.db') 
    SQLALCHEMY_TRACK_MODIFICATIONS = False