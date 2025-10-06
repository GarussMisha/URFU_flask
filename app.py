from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/1')
def page1():
    return render_template('1.html')

@app.route('/progress')
def progress():
    return render_template('progress.html')

@app.route('/user')
def user():
    ua = request.headers.get('User-Agent', '')
    lang = request.headers.get('Accept-Language', '')
    ip = request.remote_addr or ''
    return render_template('user.html', ua=ua, lang=lang, ip=ip)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)