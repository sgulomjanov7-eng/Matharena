from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index_5.html')

@app.route('/bot')
def bot_mode():
    return render_template('bot.html')

@app.route('/duel')
def duel_mode():
    return render_template('duel.html')

@app.route('/shaxmat')
def shaxmat_mode():
    return render_template('shaxmat.html')

@app.route('/shashka')
def shashka_mode():
    return render_template('shashka.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)