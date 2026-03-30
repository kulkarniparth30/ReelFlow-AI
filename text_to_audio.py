import os
from gtts import gTTS

def text_to_speech_file(text: str , folder: str) -> str:
    # Generating a unique file name for the output MP3 file
    folder = folder.strip()
    save_file_path = os.path.join("user_uploads", folder, "audio.mp3")
    
    # Ensure the directory exists
    os.makedirs(os.path.dirname(save_file_path), exist_ok=True)

    # Calling the gTTS API
    tts = gTTS(text=text, lang='en', slow=False)
    
    # Writing the audio to a file
    tts.save(save_file_path)

    print(f"{save_file_path}: A new audio file was saved successfully!")

    # Return the path of the saved audio file
    return save_file_path