# app.py

from flask import Flask, render_template
from config import Config
from models import db, User, Course

app = Flask(__name__)
app.config.from_object(Config)

# Ma'lumotlar bazasini ilovaga ulash
db.init_app(app)

# Loyihaning eng boshlang'ich qismi: Login sahifasi
@app.route('/')
def index():
    # LMS juda ko'p funksiyaga ega, biz faqatgina login sahifasini yuklaymiz
    return render_template('login.html') 

# **********************************************
# 🛑 DIQQAT: Qolgan barcha 20+ funksiyalar (Dashboard, Test, CRUD, etc) 
#           shu yerda yangi @app.route bilan qo'shilishi kerak.
# **********************************************


if __name__ == '__main__':
    with app.app_context():
        # Ma'lumotlar bazasi tuzilmalarini yaratish (faqat lokal ishlatishda)
        # Render.com da buni buyruq satri orqali qilish kerak (flask db migrate)
        db.create_all() 
    app.run(debug=True)