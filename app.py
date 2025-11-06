import gradio
from huggingface_hub import InferenceClient
import PIL.Image
import PIL.ImageEnhance

# Use Hugging Face API token with provider "nebius"
client = InferenceClient(token="YOUR_TOKEN_HERE", provider="nebius")



def query(prompt, brightness, contrast):
    # Uses `client.text_to_image(prompt, model="black-forest-labs/FLUX.1-dev")` to generate an image.
    image = client.text_to_image(prompt, model="black-forest-labs/FLUX.1-dev")
    # Applies brightness and contrast adjustments using `ImageEnhance.Brightness` and `ImageEnhance.Contrast`.
    enhancer_brightness = PIL.ImageEnhance.Brightness(image)
    image = enhancer_brightness.enhance(brightness)
    enhancer_contrast = PIL.ImageEnhance.Contrast(image)
    image = enhancer_contrast.enhance(contrast)
    # Includes all original comments.
    # Returns the enhanced image.
    return image

demo = gradio.Interface(
    fn=query,
    inputs=[
        gradio.Textbox(label="Enter your prompt"),
        gradio.Slider(minimum=0.1, maximum=3.0, step=0.1, value=1.0, label="brightness"),
        gradio.Slider(minimum=0.1, maximum=3.0, step=0.1, value=1.0, label="contrast"),
    ],
    outputs=gradio.Image(label="Generated & Enhanced Image"),
)

demo.launch(share=True)