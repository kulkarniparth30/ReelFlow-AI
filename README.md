# 🔥 ReelFlow AI

**AI-powered Instagram Reel Generator** — Upload your images, add a text description, and let AI create a fully narrated reel for you automatically.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_App-black?logo=flask)
![ElevenLabs](https://img.shields.io/badge/ElevenLabs-AI_Voice-red?logo=elevenlabs)
![FFmpeg](https://img.shields.io/badge/FFmpeg-Video_Processing-green?logo=ffmpeg)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- **🎙️ AI Voiceover Generation** — Converts your text descriptions into realistic voiceovers using ElevenLabs AI
- **🎬 Automatic Reel Creation** — Stitches uploaded images with AI-generated audio into a 1080×1920 vertical reel
- **📂 Multi-Image Upload** — Upload multiple images at once to create a slideshow-style reel
- **🎨 Modern Dark UI** — Sleek black and red themed interface with glassmorphism, micro-animations, and gradient effects
- **📱 Responsive Design** — Looks great on desktop and mobile screens
- **🖼️ Reel Gallery** — Browse and play all your generated reels in a beautiful gallery view
- **⚡ Background Processing** — Reels are generated in the background via a queue-based worker process

---

## 🛠️ Tech Stack

| Component        | Technology                          |
| ---------------- | ----------------------------------- |
| **Backend**      | Python, Flask                       |
| **Frontend**     | HTML5, CSS3, Bootstrap 5, Jinja2    |
| **AI Voice**     | ElevenLabs Text-to-Speech API       |
| **Video Engine** | FFmpeg (concat, libx264, AAC)       |
| **Font**         | Google Fonts (Inter)                |
| **Icons**        | Font Awesome 6                      |

---

## 📁 Project Structure

```
ReelFlow-AI/
├── main.py                 # Flask web server (routes & file uploads)
├── generate_process.py     # Background worker that processes the reel queue
├── text_to_audio.py        # ElevenLabs API integration for AI voiceover
├── config.py               # API keys (not tracked in git)
├── done.txt                # Tracks processed folders
├── templates/
│   ├── base.html           # Base layout with navbar & footer
│   ├── index.html          # Landing page
│   ├── create.html         # Reel creation form
│   └── gallery.html        # Reel gallery viewer
├── static/
│   ├── css/
│   │   ├── style.css       # Global styles & theme
│   │   ├── create.css      # Create page styles
│   │   └── gallery.css     # Gallery page styles
│   ├── reels/              # Generated reel videos (auto-created)
│   └── *.jpg               # Showcase images for landing page
└── user_uploads/           # Uploaded images & generated audio (auto-created)
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- **FFmpeg** — installed and available in your system PATH ([download](https://ffmpeg.org/download.html))
- **ElevenLabs API Key** — sign up at [elevenlabs.io](https://elevenlabs.io)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/kulkarniparth30/ReelFlow-AI.git
   cd ReelFlow-AI
   ```

2. **Install Python dependencies**
   ```bash
   pip install flask elevenlabs python-dotenv werkzeug
   ```

3. **Create `config.py`** in the project root with your API key:
   ```python
   ELEVENLABS_API_KEY = "your_elevenlabs_api_key_here"
   ```

4. **Create required directories and files**
   ```bash
   mkdir user_uploads
   mkdir static/reels
   echo. > done.txt
   ```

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

1. **Upload** — Go to `/create`, upload your images, and enter a text description
2. **Queue** — The uploaded files and description are saved to a unique folder in `user_uploads/`
3. **Voice Generation** — The background worker picks up new folders and generates an AI voiceover from your text using ElevenLabs
4. **Reel Stitching** — FFmpeg combines the images and audio into a vertical 1080×1920 MP4 reel
5. **Gallery** — The finished reel appears in the `/gallery` page, ready to download and share

```
User Upload → Text-to-Speech (ElevenLabs) → FFmpeg Concat → Final Reel (.mp4)
```

---

## 📸 Screenshots

| Home Page | Create Reel | Gallery |
| --------- | ----------- | ------- |
| Dark themed landing with feature cards | Upload form with AI voice input | Video gallery with reel cards |

---

## ⚙️ Configuration

| Variable             | Description                    | File       |
| -------------------- | ------------------------------ | ---------- |
| `ELEVENLABS_API_KEY` | Your ElevenLabs API key        | `config.py`|
| `UPLOAD_FOLDER`      | Upload directory (default: `user_uploads`) | `main.py` |
| Voice ID             | ElevenLabs voice preset (default: Adam) | `text_to_audio.py` |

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
