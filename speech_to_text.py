import whisper
from jiwer import wer

def run_evaluation():
    model = whisper.load_model("base")
    result = model.transcribe("Sample.wav")

    transcribed_text = result["text"]
    print("Transcribed text:")
    print(transcribed_text)

    reference = "Hey, Elishan. How are you? Where are you?"
    error = wer(reference, transcribed_text)
    print("Word Error Rate (WER):", error)

    with open("evaluation_report.txt", "w", encoding="utf-8") as f:
        f.write(f"Reference: {reference}\n")
        f.write(f"Hypothesis: {transcribed_text}\n")
        f.write(f"WER: {error:.2f}\n")

if __name__ == "__main__":
    run_evaluation()
