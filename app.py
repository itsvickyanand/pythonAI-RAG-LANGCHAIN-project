import gradio as gr
from transformers import pipeline

chatbot = pipeline(
    "text-generation",
    model="microsoft/phi-2"
)

def chat(message):
    response = chatbot(
        message,
        max_new_tokens=100
    )

    return response[0]["generated_text"]

app = gr.Interface(
    fn=chat,
    inputs="text",
    outputs="text",
    title="AI Chatbot"
)

app.launch()