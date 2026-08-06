from flask import Flask, redirect, session, render_template, request, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)
app.secret_key = 'learningFlask'

@app.route('/')
def home():
    return render_template(
        'index.html',
        username=session.get('username')
    )

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('home'))

@app.route('/help')
def help():
    return render_template('help.html', username=session.get('username'))

@app.route('/about')
def about():
    return render_template('about.html', username=session.get('username'))

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['username'] = user.username
            return redirect(url_for('home'))
        else:
            return "No user with that username exists."
    return render_template('login.html')


@app.route('/register', methods=['POST', 'GET'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        if User.query.filter_by(username=username).first():
            return "User with that username already exists."
        password = request.form.get('password')
        password2 = request.form.get('password2')
        if password == password2:
            hashed = generate_password_hash(password)
            user = User(
                username=username,
                password=hashed
            )
            db.session.add(user)
            db.session.commit()
            session['username'] = username
            return redirect(url_for('home'))
    return render_template('register.html')

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, port=8000)
