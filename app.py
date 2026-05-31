from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/kotleta')
def kotleta():
    return render_template('kotleta.html')

@app.route('/sacher')
def sacher():
    return render_template('sacher.html')

if __name__ == '__main__':
    app.run()

