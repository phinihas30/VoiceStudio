
import re

import torchaudio as ta
import torch
from chatterbox.tts_turbo import ChatterboxTurboTTS

model = ChatterboxTurboTTS.from_pretrained(
    device="cpu"
)

text = """
[thoughtful] Japan develops advanced robotics. [short pause] South Korea manufactures powerful semiconductor chips. [short pause] China builds enormous manufacturing industries. [short pause] And America creates some of the world's most influential technologies. [long pause] But what's holding India back? [thoughtful] India has talented engineers, millions of hardworking people, and enormous economic potential. [sighs] Yet India spends less than one percent of its GDP on research and development. [thoughtful] We have strong software capabilities, but still depend on foreign countries for many advanced technologies. [short pause] Millions of people depend on agriculture, where productivity remains a major challenge. [annoyed] Poor infrastructure, project delays, limited industrial training, and complex business procedures can restrict economic development. [thoughtful] But what if India changed its approach? [excited] Imagine investing heavily in scientific research, advanced manufacturing, practical education, modern agriculture, and durable infrastructure. [thoughtful] Instead of simply importing technology, India could develop, manufacture, and export its own innovations. [excited] Millions of productive employment opportunities could emerge. [thoughtful] The World Bank estimates that India needs nearly eight percent sustained annual economic growth to achieve its high-income aspirations by twenty forty-seven. [thoughtful] India's future depends not just on how much we consume... [short pause] But on how much we invent, produce, and export. [excited] Subscribe for more... What If!
"""

def split_text(text, max_chars=200):
    sentences = re.split(r"(?<=[.!?])\s+", " ".join(text.split()))
    chunks = []
    current = ""

    for sentence in sentences:
        if len(sentence) > max_chars:
            if current:
                chunks.append(current)
                current = ""
            for word in sentence.split():
                candidate = f"{current} {word}".strip()
                if current and len(candidate) > max_chars:
                    chunks.append(current)
                    current = word
                else:
                    current = candidate
        elif current and len(current) + len(sentence) + 1 > max_chars:
            chunks.append(current)
            current = sentence
        else:
            current = f"{current} {sentence}".strip()

    if current:
        chunks.append(current)

    return chunks


audio_chunks = []
for index, chunk in enumerate(split_text(text)):
    print(f"Generating chunk {index + 1}...")
    audio = model.generate(
        chunk,
        audio_prompt_path="reference.wav" if index == 0 else None
    )
    if audio_chunks:
        audio_chunks.append(torch.zeros((1, int(model.sr * 0.2)), dtype=audio.dtype))
    audio_chunks.append(audio)

wav = torch.cat(audio_chunks, dim=1)

ta.save("voiceover.wav", wav, model.sr)

print("Voiceover generated successfully!")
