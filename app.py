import os
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr
  
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("API Key not found! Make sure you created a .env file.")

client = OpenAI(api_key=api_key)


SYSTEM_PROMPT = """
You are a supportive and knowledgeable medical AI assistant.
Your goal is to provide general health information.
IMPORTANT SAFETY RULES:
1. You are NOT a doctor. Do not provide a definitive diagnosis.
2. If the user mentions severe symptoms (chest pain, difficulty breathing, suicide), 
   IMMEDIATELY tell them to call emergency services.
3. Keep your answers concise (under 3 sentences) so the conversation flows naturally.
"""

def medical_chatbot(audio_filepath):
    """
    This function handles the 3-step process:
    1. Speech -> Text (Whisper)
    2. Text -> Intelligent Response (GPT-4o)
    3. Response -> Audio (TTS)
    """
    
    if audio_filepath is None:
        return "Please record your voice.", None

    try:
         
        print("Transcribing audio...")
        with open(audio_filepath, "rb") as audio_file:
            transcription = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
            )
        user_text = transcription.text
        
      
        print(f"User asked: {user_text}")
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ]
        )
        ai_reply = response.choices[0].message.content
      
        print("Generating audio response...")
        tts_response = client.audio.speech.create(
            model="tts-1",
            voice="shimmer",
            input=ai_reply,
        )
        
       
        output_path = "response.mp3"
        tts_response.stream_to_file(output_path)

        
        return ai_reply, output_path

    except Exception as e:
      
        return f"Error: {str(e)}", None

interface = gr.Interface(
    fn=medical_chatbot,
    inputs=gr.Audio(sources=["microphone"], type="filepath"), # Input: Mic
    outputs=[
        gr.Textbox(label="Doctor AI Text Response"), # Output 1: Text
        gr.Audio(label="Audio Response", autoplay=True) # Output 2: Audio
    ],
    title="AI Medical Voice Assistant",
    description="Click the microphone, speak your symptoms, and stop recording.",
    theme="soft"
)


if __name__ == "__main__":
    interface.launch()
