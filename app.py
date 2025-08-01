import gradio as gr

def saludar(nombre):
    return f"Hola, {nombre}!"

app = gr.Interface(fn=saludar, inputs="text", outputs="text")

if __name__ == "__main__":
    app.launch()
