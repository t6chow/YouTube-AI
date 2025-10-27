# 🎓 AI Tutor - Educational Video Assistant

An AI-powered tutor that helps students learn from educational videos. Watch YouTube videos and get instant answers to your questions based on the video content using Claude AI.

## Features

- 📹 **YouTube Video Integration** - Load any YouTube video with available captions
- 📝 **Automatic Transcript Fetching** - Automatically retrieves and displays video transcripts
- 💬 **AI-Powered Q&A** - Ask questions and get intelligent answers based on video content
- 🎨 **Modern UI** - Clean, professional interface with blue education theme
- 📱 **Responsive Design** - Works seamlessly on desktop and mobile devices
- ⚡ **Real-time Chat** - Interactive chat interface with loading states and error handling

## Tech Stack

- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **Backend**: Python Flask
- **AI**: Anthropic Claude API
- **Video**: YouTube (transcript extraction via youtube-transcript-api)

## Prerequisites

- Python 3.8 or higher
- Anthropic API key (Claude)
- Internet connection

## Installation

### 1. Clone or Download this Project

```bash
cd trial1
```

### 2. Create a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Your Anthropic API Key

1. Go to [https://console.anthropic.com/](https://console.anthropic.com/)
2. Sign up or log in to your account
3. Navigate to "API Keys" section
4. Create a new API key
5. Copy the API key (it starts with `sk-ant-...`)

### 5. Create Environment File

Create a file named `.env` in the project root directory:

```bash
# Create .env file
touch .env
```

Add your API key to the `.env` file:

```env
ANTHROPIC_API_KEY=your-api-key-here
```

Replace `your-api-key-here` with your actual Anthropic API key.

## Running the Application

### 1. Start the Flask Server

```bash
python app.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
```

### 2. Open in Browser

Open your web browser and go to:
```
http://localhost:5000
```

## Usage Guide

### Loading a Video

1. **Paste YouTube URL**: Copy any YouTube video URL and paste it into the input field
2. **Click "Load Video"**: Wait for the video and transcript to load
3. **Watch & Read**: The video player and transcript will appear

### Example Video to Try

Click the example link in the app or use this URL:
```
https://www.youtube.com/watch?v=fNk_zzaMoSs
```
(3Blue1Brown - Essence of Linear Algebra)

### Asking Questions

1. **Type Your Question**: Enter a question in the chat input box
2. **Press Enter or Click Send**: Submit your question
3. **Get Answer**: The AI tutor will respond based on the video content

### Example Questions

- "What is the main topic of this video?"
- "Can you explain the concept mentioned at 2:30?"
- "What are the key takeaways?"
- "How does this relate to [specific concept]?"

## Troubleshooting

### "No transcript found for this video"

Some YouTube videos don't have captions/transcripts available. Try:
- Educational channels (Khan Academy, 3Blue1Brown, Crash Course)
- Videos with auto-generated captions enabled
- Professional educational content

### "Anthropic API key not configured"

Make sure:
1. You created the `.env` file in the project root
2. The file contains `ANTHROPIC_API_KEY=your-actual-key`
3. You restarted the Flask server after creating the `.env` file

### Port 5000 Already in Use

If port 5000 is already in use, you can change it in [app.py](app.py:155):
```python
app.run(debug=True, port=5001)  # Change to any available port
```

### Video Not Loading

- Check that the YouTube URL is valid
- Make sure the video is public and not age-restricted
- Try a different video

## Project Structure

```
trial1/
├── app.py                 # Flask backend server
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables (API keys)
├── templates/
│   └── index.html        # Frontend single-page app
└── README.md             # This file
```

## API Endpoints

### POST /api/transcript
Fetches the transcript for a YouTube video.

**Request:**
```json
{
  "video_url": "https://www.youtube.com/watch?v=VIDEO_ID"
}
```

**Response:**
```json
{
  "success": true,
  "video_id": "VIDEO_ID",
  "transcript": "Full transcript text...",
  "formatted_transcript": [
    {"timestamp": "00:00", "text": "..."},
    ...
  ]
}
```

### POST /api/ask
Asks a question about the video using Claude AI.

**Request:**
```json
{
  "transcript": "Full video transcript...",
  "question": "What is this video about?"
}
```

**Response:**
```json
{
  "success": true,
  "answer": "AI response..."
}
```

## Cost Considerations

- **Anthropic API**: Claude API charges based on tokens used. Longer videos = more tokens.
- Each question includes the full transcript in the prompt
- Monitor your API usage in the [Anthropic Console](https://console.anthropic.com/)

## Future Enhancements

Potential features to add:
- [ ] Timestamp-based questions (jump to specific parts)
- [ ] Save conversation history
- [ ] Support for multiple languages
- [ ] Video summarization
- [ ] Quiz generation from content
- [ ] Note-taking feature
- [ ] Playlist support

## License

This project is open source and available for educational purposes.

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify your API key is valid
3. Try a different YouTube video
4. Check the browser console for errors (F12)

## Acknowledgments

- **Anthropic** - Claude AI API
- **youtube-transcript-api** - YouTube transcript extraction
- **Flask** - Web framework

---

**Happy Learning! 🎓**
