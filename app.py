from flask import Flask, render_template, request
from skinbot import get_response
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def home():

    response = ""
    image_name = ""

    if request.method == "POST":

        if "message" in request.form:
            message = request.form["message"]
            response = get_response(message)

        if "image" in request.files:
            image = request.files["image"]

            if image.filename:
                image_name = image.filename
                image.save(
                    os.path.join(
                        app.config["UPLOAD_FOLDER"],
                        image_name
                    )
                )

                response = "Image uploaded successfully!"

    return render_template(
        "index.html",
        response=response,
        image_name=image_name
    )

if __name__ == "__main__":
    app.run(debug=True)
