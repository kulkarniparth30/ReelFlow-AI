from flask import Flask, render_template , request 
import uuid
import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'user_uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create" , methods=["GET", "POST"])
def create():
    myid = uuid.uuid1()
    if request.method == "POST":
        print(request.files.keys())
        rec_id = (request.form.get("uuid"))
        description = (request.form.get("text"))
        input_files = []
        for key , value in request.files.items():
            print(key , value)
            # upload the file
            file = request.files[key]
            if file:
                filename = secure_filename(file.filename)
                if(not(os.path.exists(os.path.join(app.config['UPLOAD_FOLDER'] , rec_id)))):
                    os.mkdir(os.path.join(app.config['UPLOAD_FOLDER'], rec_id))
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], rec_id , filename)) 
                input_files.append(filename) 
            # capture the description and save it to the file
            with open(os.path.join(app.config['UPLOAD_FOLDER'], rec_id , "description.txt") , "w") as f:
                f.write(description)

        for fl in input_files:
            with open(os.path.join(app.config['UPLOAD_FOLDER'] , rec_id , "input.txt") , "a") as f:
                f.write(f"file '{fl}'\nduration 1\n")

    return render_template("create.html" , myid = myid)

@app.route("/gallery")
def gallery():
    reels = os.listdir("static/reels") 
    print(reels)
    return render_template("gallery.html" , reels = reels)

app.run(debug=True)