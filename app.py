from flask import Flask, Response
import requests

app = Flask(__name__)

ZIP_URL = "https://ton-stockage.com/monfichier.zip"

@app.route("/download")
def download():
    r = requests.get(ZIP_URL, stream=True)
    return Response(
        r.iter_content(chunk_size=8192),
        content_type="application/zip",
        headers={"Content-Disposition": "attachment; filename=monfichier.zip"}
    )
