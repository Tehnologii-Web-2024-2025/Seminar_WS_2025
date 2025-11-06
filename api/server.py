from flask import Flask
import bestjobs_scraper

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello, World!'

@app.route('/hello')
def greet():
    return {"status": "running"}

if __name__ == '__main__':
    app.run(debug=True)