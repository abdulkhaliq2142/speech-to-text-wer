# Speech-to-Text & WER Evaluator 🎙️📊

An AI-powered speech transcription and evaluation system. This tool uses OpenAI's **Whisper** model to provide high-accuracy transcriptions and calculates the **Word Error Rate (WER)** to evaluate the transcription quality against a reference text.

## 🚀 Key Features

### 🎙️ AI Transcription
*   **OpenAI Whisper Integration**: Leverages the powerful 'base' Whisper model for robust speech-to-text conversion.
*   **Multi-Format Support**: Supports common audio formats including `.mp3`, `.wav`, and `.m4a`.
*   **Local Processing**: All transcriptions are processed locally for privacy and speed.

### 📈 Quality Evaluation
*   **Word Error Rate (WER)**: Automatically calculates the WER percentage when a reference text is provided.
*   **Visual Analytics**: Integrated graph data to visualize the error rate and transcription length.

### 🌐 Modern Web Interface
*   **Clean UI**: Simple and intuitive interface for uploading audio and viewing results.
*   **Real-Time Feedback**: Instant transcription and error reporting.

## 🛠️ Technology Stack
*   **Backend**: Python (Flask Framework).
*   **AI Model**: OpenAI Whisper.
*   **Evaluation Library**: JiWER (for Word Error Rate).
*   **Frontend**: HTML5, CSS3, Jinja2 Templates.

## 📸 Screenshots
*(Screenshot will be added here)*

## 🚀 How to Run

### Prerequisites
- Python 3.7 or higher
- FFmpeg (required by Whisper for audio processing)

### Installation Steps

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/speech-to-text-wer.git
   cd speech-to-text-wer
   ```

2. **Create Virtual Environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install FFmpeg**
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg`

4. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Application**
   ```bash
   python app.py
   ```

6. **Access the Web Interface**
   - Open your browser and navigate to: `http://127.0.0.1:5000`
   - The application will be running on port 5000

### Usage Instructions
1. Upload an audio file (MP3, WAV, or M4A format)
2. Optionally provide a reference text for WER calculation
3. Click "Transcribe" to process the audio
4. View the transcription results and error rate (if reference text provided)
5. Downloaded results are stored in the `uploads/` folder

## 📁 Project Structure
```
speech-to-text-wer/
├── app.py                 # Main Flask application
├── speech_to_text.py      # Speech-to-text processing module
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── static/
│   └── style.css         # CSS styling
├── templates/
│   └── index.html        # Web interface template
└── uploads/              # Audio file uploads (gitignored)
```

## ⚙️ Configuration
- **Model**: Uses Whisper "base" model by default (244M parameters)
- **Upload Folder**: `./uploads/` (created automatically)
- **Supported Audio Formats**: MP3, WAV, M4A
- **Port**: 5000 (default Flask development server)

## 🐛 Troubleshooting
| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'flask'` | Run `pip install -r requirements.txt` |
| `FFmpeg not found` | Ensure FFmpeg is installed and added to system PATH |
| `Port 5000 already in use` | Change port in `app.py` or kill process using port 5000 |
| `Transcription errors` | Verify audio file format is MP3, WAV, or M4A |

## 📝 License
This project is open source and available for educational and professional use.

---
Empowering communication through AI. 🚀
