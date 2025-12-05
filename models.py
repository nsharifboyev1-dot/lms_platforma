# models.py

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Foydalanuvchi modeli (Student, Teacher, Admin uchun)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), default='student') # 'student', 'teacher', 'admin'
    
    def __repr__(self):
        return f'<User {self.username}>'

# Kurs modeli
class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    # lessons = db.relationship('Lesson', backref='course', lazy=True)