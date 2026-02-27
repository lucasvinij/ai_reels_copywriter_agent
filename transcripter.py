import os, json, math
from groq import Groq
from moviepy import VideoFileClip
from pydub import AudioSegment

client = Groq()
BASE = "videos"
out = []

def transcribe_chunk(path):
    with open(path, "rb") as a:
        return client.audio.transcriptions.create(
            file=a,
            model="whisper-large-v3"
        ).text

for root, _, files in os.walk(BASE):
    for f in files:
        if f.lower().endswith((".mp4", ".mkv", ".mov", ".avi")):
            path = os.path.join(root, f)
            creator = os.path.relpath(root, BASE).split(os.sep)[0]

            # extrai audio otimizado (mono 16k)
            wav = "temp.wav"
            VideoFileClip(path).audio.write_audiofile(
                wav, fps=16000, nbytes=2, codec="pcm_s16le", logger=None
            )

            audio = AudioSegment.from_wav(wav)
            chunk_ms = 5 * 60 * 1000  # 5 min
            parts = math.ceil(len(audio) / chunk_ms)

            full_text = ""
            for i in range(parts):
                chunk = audio[i*chunk_ms:(i+1)*chunk_ms]
                chunk_name = f"chunk{i}.wav"
                chunk.export(chunk_name, format="wav")
                full_text += transcribe_chunk(chunk_name) + " "
                os.remove(chunk_name)

            os.remove(wav)

            out.append({
                "creator": creator,
                "video": f,
                "transcription": full_text.strip()
            })

json.dump(out, open("transcricoes.json", "w"), indent=2, ensure_ascii=False)