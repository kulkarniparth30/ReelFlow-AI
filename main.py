from flask import Flask, render_template, request, jsonify, send_from_directory
import uuid
import os
import json
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'user_uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'avif', 'webp'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["GET", "POST"])
def create():
    myid = uuid.uuid1()
    if request.method == "POST":
        rec_id = request.form.get("uuid")
        description = request.form.get("text")
        music = request.form.get("music", "none")
        transition = request.form.get("transition", "none")
        
        # Ensure upload directory exists
        upload_dir = os.path.join(app.config['UPLOAD_FOLDER'], rec_id)
        os.makedirs(upload_dir, exist_ok=True)
        
        input_files = []
        captions = {}
        
        for key, value in request.files.items():
            idx = key.replace("file", "")
            img_duration = request.form.get(f"duration{idx}", "1")
            img_caption = request.form.get(f"caption{idx}", "")
            
            if not img_duration or not img_duration.strip():
                img_duration = "1"
            
            file = request.files[key]
            if file and file.filename:
                filename = secure_filename(file.filename)
                file.save(os.path.join(upload_dir, filename))
                input_files.append((filename, img_duration))
                captions[filename] = img_caption.strip()
        
        # Save description
        with open(os.path.join(upload_dir, "description.txt"), "w") as f:
            f.write(description)
        
        # Save input.txt for FFmpeg
        with open(os.path.join(upload_dir, "input.txt"), "w") as f:
            for fl, dur in input_files:
                f.write(f"file '{fl}'\nduration {dur}\n")
        
        # Save captions
        with open(os.path.join(upload_dir, "captions.json"), "w") as f:
            json.dump(captions, f)
        
        # Save music choice
        with open(os.path.join(upload_dir, "music.txt"), "w") as f:
            f.write(music)
        
        # Save transition choice
        with open(os.path.join(upload_dir, "transition.txt"), "w") as f:
            f.write(transition)
        
        # Set initial status
        with open(os.path.join(upload_dir, "status.txt"), "w") as f:
            f.write("queued")
        
        return jsonify({"status": "ok", "id": rec_id})
    
    # GET request: list available songs
    songs = []
    songs_dir = os.path.join("static", "songs")
    if os.path.exists(songs_dir):
        songs = [f for f in os.listdir(songs_dir) if f.endswith('.mp3')]
        songs.sort()
    
    return render_template("create.html", myid=myid, songs=songs)

@app.route("/status/<reel_id>")
def status(reel_id):
    status_file = os.path.join(app.config['UPLOAD_FOLDER'], reel_id, "status.txt")
    if os.path.exists(status_file):
        with open(status_file, "r") as f:
            current_status = f.read().strip()
        return jsonify({"status": current_status})
    return jsonify({"status": "queued"})

@app.route("/download/<filename>")
def download(filename):
    return send_from_directory("static/reels", filename, as_attachment=True)

@app.route("/gallery")
def gallery():
    reels = []
    reels_dir = "static/reels"
    if os.path.exists(reels_dir):
        reels = [f for f in os.listdir(reels_dir) if f.endswith('.mp4')]
    return render_template("gallery.html", reels=reels)

if __name__ == "__main__":
    app.run(debug=True)