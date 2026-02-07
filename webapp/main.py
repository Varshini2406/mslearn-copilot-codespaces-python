# Add hashlib for checksum calculation
import hashlib
import os
import base64
from typing import Union
from os.path import dirname, abspath, join
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

current_dir = dirname(abspath(__file__))
static_path = join(current_dir, "static")


app = FastAPI()
app.mount("/ui", StaticFiles(directory=static_path), name="ui")

# Pydantic model for input text


# Pydantic model for input text
class InputText(BaseModel):
    text: str


# Endpoint to accept text and return checksum
@app.post('/checksum')
def checksum(input_text: InputText):
    """
    Accepts JSON with a 'text' field and returns its SHA256 checksum.
    Example POST body:
    {
        "text": "hello world"
    }
    """
    sha256 = hashlib.sha256(input_text.text.encode('utf-8')).hexdigest()
    return {"checksum": sha256}


class Body(BaseModel):
    length: Union[int, None] = 20


@app.get('/')
def root():
    html_path = join(static_path, "index.html")
    return FileResponse(html_path)


@app.post('/generate')
def generate(body: Body):
    """
    Generate a pseudo-random token ID of twenty characters by default.
    Example POST request body:

    {
        "length": 20
    }
    """
    string = base64.b64encode(os.urandom(64))[:body.length].decode('utf-8')
    return {'token': string}