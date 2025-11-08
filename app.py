from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    habar = "Bosh sahifa - asosiy sahifa"
    return render_template('index.html', habar=habar)

@app.route('/haqida')
def about():
    mess = "Lorem ipsum dolor sit amet consectetur adipisicing."
    return render_template('about.html', mess=mess)

@app.route('/contact')
def contact():
    loyiha = 'Lorem ipsum dolor sit amet.'
    return render_template('contact.html', loyiha=loyiha)

@app.route('/blog')
def blog():
    text = 'Lorem ipsum dolor sit amet, consectetur adipisicing elit. Aliquam, velit!'
    return render_template('blog.html', text=text)

if __name__ == '__main__':
    app.run(debug=True)
