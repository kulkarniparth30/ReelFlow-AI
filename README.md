# 🔥 ReelFlow AI

**AI-powered Instagram Reel Generator** — Upload your images, add a text description, choose music & transitions, and let AI create a fully narrated reel for you automatically.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_App-black?logo=flask)
![gTTS](https://img.shields.io/badge/gTTS-Text_to_Speech-orange)
![FFmpeg](https://img.shields.io/badge/FFmpeg-Video_Processing-green?logo=ffmpeg)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- **🎙️ AI Voiceover Generation** — Converts your text descriptions into voiceovers using Google Text-to-Speech (gTTS) — completely free, no API key needed
- **🎬 Automatic Reel Creation** — Stitches uploaded images with AI-generated audio into a 1080×1920 vertical reel
- **📂 Multi-Image Upload** — Upload multiple images at once to create a slideshow-style reel
- **⏱️ Per-Image Duration** — Set individual display durations for each uploaded image
- **📝 Text Overlays** — Add captions per image that get burned onto the video
- **🎵 Background Music** — Mix background music tracks behind the voiceover at the perfect volume
- **🎞️ 8+ Transition Effects** — Fade, Ken Burns Zoom, Zoom Out, Slide Left/Right, Blur, Rotate, or Hard Cut
- **📊 Real-Time Progress** — Live progress bar tracks your reel through each stage (Queued → Audio → Video → Done)
- **🔔 Navigation Resilience** — Navigate freely while your reel generates; a glowing navbar indicator keeps you updated
- **⬇️ Download & Share** — One-click download and copy-link buttons on every reel in the gallery
- **🎨 Premium Dark UI** — Sleek 3D glassmorphism interface with floating shapes, interactive tilt cards, and micro-animations
- **📱 Responsive Design** — Looks great on desktop and mobile at any zoom level

---

## 🛠️ Tech Stack

| Component        | Technology                          |
| ---------------- | ----------------------------------- |
| **Backend**      | Python, Flask                       |
| **Frontend**     | HTML5, CSS3, Bootstrap 5, Jinja2    |
| **AI Voice**     | gTTS (Google Text-to-Speech)        |
| **Video Engine** | FFmpeg (concat, libx264, AAC, amix) |
| **Font**         | Google Fonts (Inter)                |
| **Icons**        | Font Awesome 6                      |

---

## 📁 Project Structure

```
ReelFlow-AI/
├── main.py                 # Flask web server (routes, file uploads, API endpoints)
├── generate_process.py     # Background worker that processes the reel queue
├── text_to_audio.py        # gTTS integration for AI voiceover generation
├── config.py               # Configuration file (gitignored)
├── done.txt                # Tracks processed folders
├── templates/
│   ├── base.html           # Base layout with navbar, footer & processing indicator
│   ├── index.html          # Landing page with 3D effects & feature showcase
│   ├── create.html         # Reel creation form with live progress tracking
│   └── gallery.html        # Reel gallery with download & share buttons
├── static/
│   ├── css/
│   │   ├── style.css       # Global styles, 3D effects & theme
│   │   ├── create.css      # Create page glassmorphism styles
│   │   └── gallery.css     # Gallery page styles
│   ├── songs/              # Background music tracks (.mp3)
│   ├── reels/              # Generated reel videos (auto-created)
│   └── *.jpg               # Showcase images for landing page
└── user_uploads/           # Uploaded images & generated audio (auto-created)
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- **FFmpeg** — installed and available in your system PATH ([download](https://ffmpeg.org/download.html))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/kulkarniparth30/ReelFlow-AI.git
   cd ReelFlow-AI
   ```

2. **Install Python dependencies**
   ```bash
   pip install flask gTTS werkzeug
   ```

3. **Create required directories and files**
   ```bash
   mkdir user_uploads
   mkdir static/reels
   echo. > done.txt
   ```

4. **(Optional) Add background music**
   Place `.mp3` files in the `static/songs/` directory. They will automatically appear in the music dropdown.

### Running the App

You need to start **two processes** in separate terminals:

**Terminal 1 — Flask Web Server:**
```bash
python main.py
```

**Terminal 2 — Background Reel Processor:**
```bash
python generate_process.py
```

Then open **http://127.0.0.1:5000** in your browser.

---

## 📖 How It Works

1. **Upload** — Go to `/create`, upload images, set durations, add captions, and enter a voiceover script
2. **Customize** — Choose a background music track and transition effect
3. **Generate** — Click "Create Reel" and watch the real-time progress bar
4. **Queue** — The background worker generates the voiceover and stitches everything together with FFmpeg
5. **Gallery** — The finished reel appears in `/gallery` with download and share buttons

```
User Upload → Text-to-Speech (gTTS) → FFmpeg (transitions + captions + music) → Final Reel (.mp4)
```

---

## 🎞️ Available Transitions

| Transition      | Description                           |
| --------------- | ------------------------------------- |
| **None**        | Hard cut between images               |
| **Fade**        | Smooth fade in/out                    |
| **Ken Burns**   | Cinematic slow zoom in                |
| **Zoom Out**    | Starts zoomed in, slowly pulls back   |
| **Slide Left**  | Smooth horizontal scroll left         |
| **Slide Right** | Smooth horizontal scroll right        |
| **Blur**        | Brief blur pulse between images       |
| **Rotate**      | Subtle rotation oscillation           |

---

## 📸 Screenshots

| Home Page | Create Reel | Gallery |
| --------- | ----------- | ------- |
| 3D themed landing with floating shapes & tilt cards | Upload form with captions, music & transitions | Video gallery with download & share |

---

## ⚙️ Configuration

| Variable        | Description                                        | File       |
| --------------- | -------------------------------------------------- | ---------- |
| `UPLOAD_FOLDER` | Upload directory (default: `user_uploads`)          | `main.py`  |
| Songs directory | Background music files in `static/songs/`           | Filesystem |

> **Note:** No API keys are required! This project uses gTTS (Google Text-to-Speech) which is completely free and works offline.

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Parth Kulkarni** — [@kulkarniparth30](https://github.com/kulkarniparth30)

---

<p align="center">Made with ❤️ and AI</p>
