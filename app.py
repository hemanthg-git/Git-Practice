from flask import Flask

app = Flask(__name__)
change1
change2
@app.route('/')
def home():
    return "Hello, Welcome to my Flask App!"

@app.route('/about')
def about():
    return "This is the About Page."

if __name__ == '__main__':
    app.run(debug=True)
