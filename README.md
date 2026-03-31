# AI Medical Voice Assistant

A small Gradio app that turns microphone input into a text and audio response using OpenAI:

1. Speech-to-text with Whisper
2. Response generation with GPT-4o
3. Text-to-speech with OpenAI TTS

The app is designed to provide general health information only. It is **not** a substitute for medical advice or diagnosis.

## Requirements

- Python 3.10+
- An OpenAI API key
- Microphone access in your browser

## Setup

1. Create and activate a virtual environment if you do not already have one.

2. Install the dependencies:

   ```bash
   pip install openai gradio python-dotenv
   ```

3. Create a `.env` file in the project root:

   ```env
   OPENAI_API_KEY=your_api_key_here
   ```

## Run the app

Start the Gradio interface with:

```bash
python app.py
```

Gradio will print a local URL in the terminal. Open it in your browser, allow microphone access, and record your symptoms or question.

## How it works

The app:

- loads your API key from `.env`
- transcribes recorded audio with `whisper-1`
- sends the transcript to `gpt-4o`
- generates an audio reply with `tts-1`

The synthesized response is saved as `response.mp3` in the project root.

## Safety notes

- The assistant is explicitly instructed not to provide a definitive diagnosis.
- If the user mentions severe symptoms such as chest pain, difficulty breathing, or suicide, the model should direct them to emergency services immediately.
- Keep in mind that AI-generated health information can be incomplete or inaccurate.

## Project files

- `app.py` - main Gradio app
- `response.mp3` - generated audio response

## Troubleshooting

- If the app exits with `API Key not found!`, confirm that `.env` exists and contains `OPENAI_API_KEY`.
- If the microphone does not work, check browser permissions and make sure the audio source is set to microphone input.
- If a request fails, verify that your OpenAI account has access to the required models and that your network connection is working.
