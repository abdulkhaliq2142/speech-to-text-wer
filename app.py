from flask import Flask, render_template, request
import whisper
from jiwer import wer
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["ALLOWED_EXTENSIONS"] = {"mp3", "wav", "m4a"}  # Allow only audio files
model = whisper.load_model("base")

# Create uploads folder if it doesn't exist
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# Helper function to check allowed file extensions
def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in app.config["ALLOWED_EXTENSIONS"]

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", result=None, graph_data=None)

@app.route("/transcribe", methods=["POST"])
def transcribe():
    if "audio" not in request.files:
        return render_template("index.html", result={"error": "No audio file found!"}, graph_data=None)

    audio = request.files["audio"]
    reference = request.form.get("reference", "").strip()

    if audio and audio.filename != "":
        # Check if the file extension is allowed
        if not allowed_file(audio.filename):
            return render_template("index.html", result={"error": "Invalid file type. Only mp3, wav, m4a are allowed."}, graph_data=None)

        filename = secure_filename(audio.filename)
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

        try:
            audio.save(filepath)
        except Exception as e:
            return render_template("index.html", result={"error": f"File save error: {e}"}, graph_data=None)

        try:
            result = model.transcribe(filepath)
            text = result["text"]
        except Exception as e:
            return render_template("index.html", result={"error": f"Transcription error: {e}"}, graph_data=None)

        # Word Error Rate Calculation
        wer_percent = None
        if reference:
            try:
                error = wer(reference.lower(), text.lower())  # Lowercase for fair comparison
                wer_percent = round(min(error * 100, 100), 2)  # Clamp to 100%
            except Exception as e:
                wer_percent = None

        # Data for graph
        graph_data = {
            "labels": ["WER", "Transcribed Text"],
            "values": [wer_percent if wer_percent else 0, len(text.split())]  # Show WER and word count of transcribed text
        }

        return render_template("index.html", result={
            "transcription": text,
            "wer": wer_percent
        }, graph_data=graph_data)

    return render_template("index.html", result={"error": "No file selected!"}, graph_data=None)

if __name__ == "__main__":
    app.run(debug=True)
