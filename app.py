import os
from flask import Flask, render_template, request
<<<<<<< HEAD
from predictor import check

author = 'TEAM DELTA'

app = Flask(__name__, static_folder="images")
=======
from predictor2 import check

# author = 'TEAM DELTA'

app = Flask(__name__,template_folder="templates",static_folder="images")
>>>>>>> ee3b177c924515987bda83fb9ee8bc0c3630d15d

APP_ROOT = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'GET':
        return render_template("upload.html")
    target = os.path.join(APP_ROOT, 'images/')
    print(target)

    if not os.path.isdir(target):
        os.mkdir(target)

    for file in request.files.getlist('file'):
        print(file)
        filename = file.filename
        print(filename)
        dest = '/'.join([target, filename])
        print(dest)
        file.save(dest)

    status = check(filename)
    return render_template('result.html', image_name=filename, predvalue=status)

<<<<<<< HEAD
if __name__ == "main":
=======
if __name__ == "__main__":
>>>>>>> ee3b177c924515987bda83fb9ee8bc0c3630d15d
    app.run(port=4555, debug=True)