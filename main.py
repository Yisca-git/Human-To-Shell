import os
from groq import Groq
from dotenv import load_dotenv
import gradio as gr

def main():
    load_dotenv()
    
    # Load system prompt
    with open('level3.md', 'r', encoding='utf-8') as f:
        system_prompt = f.read().strip()

    # Initialize GROQ client
    api_key = os.getenv('GROQ_API_KEY')
    if not api_key:
        print("Please set the GROQ_API_KEY environment variable.")
        return

    client = Groq(api_key=api_key)

    def chat(message, history):
        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": message}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {e}"

    demo = gr.ChatInterface(fn=chat, title="GROQ Agent")
    demo.launch()

if __name__ == "__main__":
    main()
