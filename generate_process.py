# This file looks for new folders in the user_uploads folder and generates reels for them
import os 
from text_to_audio import text_to_speech_file
import time
import subprocess 
import json


def update_status(folder, status):
    """Write the current processing status to status.txt"""
    status_file = f"user_uploads/{folder}/status.txt"
    with open(status_file, "w") as f:
        f.write(status)
    print(f"[{folder}] Status: {status}")


def text_to_audio(folder):
    print("Generating audio for folder", folder)
    update_status(folder, "audio")
    with open(f"user_uploads/{folder}/description.txt") as f:
        text = f.read()
    print(text, folder)
    text_to_speech_file(text, folder)


def get_music_choice(folder):
    """Read the music choice for this reel"""
    music_file = f"user_uploads/{folder}/music.txt"
    if os.path.exists(music_file):
        with open(music_file) as f:
            return f.read().strip()
    return "none"


def get_transition_choice(folder):
    """Read the transition choice for this reel"""
    transition_file = f"user_uploads/{folder}/transition.txt"
    if os.path.exists(transition_file):
        with open(transition_file) as f:
            return f.read().strip()
    return "none"


def get_captions(folder):
    """Read captions for images"""
    captions_file = f"user_uploads/{folder}/captions.json"
    if os.path.exists(captions_file):
        with open(captions_file) as f:
            return json.load(f)
    return {}


def get_input_files_and_durations(folder):
    """Parse input.txt to get file list and durations"""
    input_file = f"user_uploads/{folder}/input.txt"
    files = []
    durations = []
    if os.path.exists(input_file):
        with open(input_file) as f:
            lines = f.readlines()
        for i in range(0, len(lines), 2):
            if i < len(lines):
                filename = lines[i].strip().replace("file '", "").replace("'", "")
                dur = 1.0
                if i + 1 < len(lines):
                    try:
                        dur = float(lines[i+1].strip().replace("duration ", ""))
                    except ValueError:
                        dur = 1.0
                files.append(filename)
                durations.append(dur)
    return files, durations


def build_vf_filter(folder, transition, captions, files, durations):
    """Build the complete video filter string"""
    filters = []
    total_duration = sum(durations)
    
    # Base scaling filter - always needed
    base_filter = "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black"
    filters.append(base_filter)
    
    # Transition effects
    if transition == "zoom":
        # Ken Burns slow zoom IN effect
        filters = [f"zoompan=z='min(zoom+0.0015,1.5)':d=25*{total_duration}:s=1080x1920:fps=30"]
    elif transition == "zoom_out":
        # Zoom OUT effect - starts zoomed in, pulls back
        filters = [f"zoompan=z='if(lte(zoom,1.0),1.5,max(1.001,zoom-0.0015))':d=25*{total_duration}:s=1080x1920:fps=30"]
    elif transition == "fade":
        # Fade in effect
        filters.append("fade=t=in:st=0:d=0.5")
        # Fade out at end
        filters.append(f"fade=t=out:st={max(0, total_duration - 0.5)}:d=0.5")
    elif transition == "slide_left":
        # Slide images from right to left with smooth scroll
        filters.append("scroll=horizontal=-0.002:vertical=0")
    elif transition == "slide_right":
        # Slide images from left to right
        filters.append("scroll=horizontal=0.002:vertical=0")
    elif transition == "blur":
        # Start blurry, become clear (each image)
        filters.append("boxblur=luma_radius=10:luma_power=1:enable='lt(mod(t,2),0.4)'")
    elif transition == "rotate":
        # Very gentle rotation effect
        filters.append(f"rotate='0.01*sin(2*PI*t/{max(1,total_duration)})':fillcolor=black")
    
    # Text overlay from captions
    if captions and files:
        time_offset = 0
        for i, filename in enumerate(files):
            caption_text = captions.get(filename, "")
            if caption_text:
                safe_text = caption_text.replace("'", "\\'").replace(":", "\\:").replace("%", "%%")
                end_time = time_offset + durations[i]
                drawtext = (
                    f"drawtext=text='{safe_text}'"
                    f":fontsize=42"
                    f":fontcolor=white"
                    f":borderw=3"
                    f":bordercolor=black"
                    f":x=(w-text_w)/2"
                    f":y=h-120"
                    f":enable='between(t,{time_offset},{end_time})'"
                )
                filters.append(drawtext)
            time_offset += durations[i]
    
    return ",".join(filters)


def create_reel(folder):
    update_status(folder, "video")
    
    music = get_music_choice(folder)
    transition = get_transition_choice(folder)
    captions = get_captions(folder)
    files, durations = get_input_files_and_durations(folder)
    
    # Build the video filter
    vf_filter = build_vf_filter(folder, transition, captions, files, durations)
    
    # Build the FFmpeg command
    if music != "none" and os.path.exists(f"static/songs/{music}"):
        # With background music: mix voiceover + music
        command = (
            f'ffmpeg -y -f concat -safe 0 -i user_uploads/{folder}/input.txt '
            f'-i user_uploads/{folder}/audio.mp3 '
            f'-i static/songs/{music} '
            f'-vf "{vf_filter}" '
            f'-filter_complex "[1:a]volume=1.0[voice];[2:a]volume=0.2[bg];[voice][bg]amix=inputs=2:duration=shortest[aout]" '
            f'-map 0:v -map "[aout]" '
            f'-c:v libx264 -c:a aac -shortest -r 30 -pix_fmt yuv420p '
            f'static/reels/{folder}.mp4'
        )
    else:
        # Without background music: voiceover only
        command = (
            f'ffmpeg -y -f concat -safe 0 -i user_uploads/{folder}/input.txt '
            f'-i user_uploads/{folder}/audio.mp3 '
            f'-vf "{vf_filter}" '
            f'-c:v libx264 -c:a aac -shortest -r 30 -pix_fmt yuv420p '
            f'static/reels/{folder}.mp4'
        )
    
    print(f"Running FFmpeg: {command}")
    subprocess.run(command, shell=True, check=True)
    print("Generating reel for folder", folder)


if __name__ == "__main__":
    while True: 
        print("Processing queue.....")    
        with open("done.txt", "r") as f:
            done_folders = f.readlines()

        done_folders = [f.strip() for f in done_folders]
        folders = os.listdir("user_uploads")
        
        for folder in folders:        
            if folder not in done_folders:
                try:
                    update_status(folder, "queued")
                    text_to_audio(folder)
                    create_reel(folder)
                    update_status(folder, "done")
                    with open("done.txt", "a") as f:
                        f.write(folder + "\n")
                except Exception as e:
                    print(f"Error processing {folder}: {e}")
                    update_status(folder, f"error: {e}")

        time.sleep(4)        
