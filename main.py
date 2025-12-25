from config import HF_API_KEY
import requests
from PIL import Image
import io
import os
from colorama import init, Fore, Style
import json

init(autoreset=True)

def query_hf_api(api_url, payload=None, files=None, method="post"):
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    try:
        if method.lower() == "post":
            response = requests.post(api_url, headers=headers, json=payload, files=files)
        else:
            response = requests.get(api_url, headers=headers, params=payload)
        if response.status_code != 200:
            raise Exception(f"Status {response.status_code}: {response.text}")
        return response.content
    except Exception as e:
        print(f"{Fore.RED}X Error while calling API: {e}")
        raise
def get_basic_caption(image, model="nplconnect/vit-gpt2-image-captionig"):
    print(f"{Fore.YELLOW}???? Generating basic caption using vit-gpt2-image-captioning ...")
    api_url = f"https://api-inference.huggingface.co/modules/{model}"
    buffered = io.BytesIO()
    image.save(buffered, format="JPEG")
    buffered.seek(0)
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    response = requests.post(api_url, headers=headers, data=buffered.read())
    result = response.json()
    if isinstance(result, dict) and "error" in result:
        return f"[Error] {result['error']}"
    caption = result[0].get("generated_text", "No caption generated.")