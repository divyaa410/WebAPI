from gtts import gTTS 
import os
text="hello how are you"
tts=gTTS(text)
audio_path="audio"
filename=os.path.join(audio_path,"output.mp3")
tts.save(filename)