# VoiceStudio

VoiceStudio turns an English narration script into a single WAV file on the CPU. It uses [Chatterbox Turbo](https://github.com/resemble-ai/chatterbox) and a short recording you provide. The included example is a “What If” narration about technology and economic development in India.

## Quick start on Windows

Use Python 3.11 and PowerShell. After cloning the repository, run the following commands from the project folder. They use the virtual environment directly, so you can leave your PowerShell execution policy unchanged.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

1. Record about 10 seconds of clean speech in a quiet room. Use your own voice or a voice you have permission to use.
2. Save the recording as `reference.wav` next to [generate_voice.py](generate_voice.py). Keep it on your computer.
3. Open the script and replace the words inside the triple quotes assigned to `text`. Keep both sets of triple quotes. You can also leave the sample text in place for a first run.
4. From the project folder, run the script.

```powershell
.\.venv\Scripts\python.exe .\generate_voice.py
```

The first run downloads model files, so it needs internet access and may take a while. The script prints progress for each chunk. Listen to `voiceover.wav` in the current working directory when it finishes. **Move or rename that file before another run if you want to keep it.**

## How the narration is assembled

- The script normalizes whitespace and groups sentences into chunks targeting 200 characters. It splits longer sentences at word boundaries.
- The first generation call supplies `reference.wav`. Later calls reuse the same model instance.
- The script inserts 0.2 seconds of silence between chunks and writes the joined audio at the model's sample rate.

Bracketed cues in the example pass straight to the speech model. A cue such as `[short pause]` does not set an exact duration. If a cue is read aloud, remove it or use punctuation.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Missing reference file | Run `Test-Path .\reference.wav` in PowerShell. It should return `True` in the folder where you launch the script. |
| Module import error | Use the same virtual environment for installation and generation. Run `.\.venv\Scripts\python.exe -m pip check` to check dependencies. |
| Slow generation | Try a single sentence first. CPU generation can take longer than playback. |

## Files and privacy

The repository includes the script, [dependencies](requirements.txt) and [Git ignore rules](.gitignore). Recordings and model files are supplied locally. Review staged changes before pushing, especially if you have added audio or local settings.
