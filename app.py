from flask import Flask, render_template, request
from skinbot import get_response, analyze_image

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""
    image_name = ""

    if request.method == "POST":

        message = request.form.get("message", "").strip()

        if message:
            response = get_response(message)

        image = request.files.get("image")

        if image and image.filename:
            mime_type = image.mimetype

            if mime_type not in [
                "image/jpeg", "image/png", "image/webp"
            ]:
                response = "Please upload a JPG, PNG or WEBP image."
            else:
                image_bytes = image.read()
                response = analyze_image(image_bytes, mime_type)
                image_name = image.filename

    return render_template(
        "index.html",
        response=response,
        image_name=image_name
    )

if __name__ == "__main__":
    app.run(debug=True)
