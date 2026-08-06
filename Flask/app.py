from flask import Flask, redirect, session, render_template, request, url_for
app = Flask(__name__)

@app.route('/')
def home():
    return render_template(
        'index.html',
        loggedIn=session.get('loggedIn', False)
    )

@app.route('/logout')
def logout():
    session['loggedIn'] = False
    return redirect(url_for('home'))

@app.route('/help')
def help():
    return render_template('help.html', loggedIn=session.get('loggedIn', False))

@app.route('/me')
def about():
    return render_template('about.html', loggedIn=session.get('loggedIn', False))

app.secret_key = 'learningFlask'

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        print(request.form)
        session['loggedIn'] = True
        return redirect(url_for('home'))
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/me')
def me():
    return render_template('me.html', loggedIn=session.get('loggedIn', False))

if __name__ == '__main__':
    app.run(debug=True, port=8000)