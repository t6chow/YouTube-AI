import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound, VideoUnavailable
import anthropic
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Get API key from environment
ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')

def extract_video_id(url):
    """Extract YouTube video ID from various URL formats"""
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
        r'youtube\.com\/watch\?.*v=([^&\n?#]+)',
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)

    # If no pattern matches, assume it's already a video ID
    return url

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/transcript', methods=['POST'])
def get_transcript():
    """Fetch transcript for a YouTube video"""
    try:
        data = request.json
        video_url = data.get('video_url', '')

        if not video_url:
            return jsonify({'error': 'Video URL is required'}), 400

        # Extract video ID from URL
        video_id = extract_video_id(video_url)

        if not video_id:
            return jsonify({'error': 'Invalid YouTube URL'}), 400

        # Fetch transcript using the new API
        api = YouTubeTranscriptApi()
        transcript_result = api.fetch(video_id)

        # Combine all transcript segments into full text
        full_transcript = ' '.join([snippet.text for snippet in transcript_result.snippets])

        # Also return formatted transcript with timestamps
        formatted_transcript = []
        for snippet in transcript_result.snippets:
            minutes = int(snippet.start // 60)
            seconds = int(snippet.start % 60)
            timestamp = f"{minutes:02d}:{seconds:02d}"
            formatted_transcript.append({
                'timestamp': timestamp,
                'text': snippet.text
            })

        return jsonify({
            'success': True,
            'video_id': video_id,
            'transcript': full_transcript,
            'formatted_transcript': formatted_transcript
        })

    except TranscriptsDisabled:
        return jsonify({
            'error': 'Transcripts are disabled for this video'
        }), 400

    except NoTranscriptFound:
        return jsonify({
            'error': 'No transcript found for this video. The video may not have captions available.'
        }), 400

    except VideoUnavailable:
        return jsonify({
            'error': 'Video unavailable. Please check the URL and try again.'
        }), 400

    except Exception as e:
        return jsonify({
            'error': f'An error occurred: {str(e)}'
        }), 500

@app.route('/api/ask', methods=['POST'])
def ask_question():
    """Handle Q&A using Claude API"""
    try:
        data = request.json
        transcript = data.get('transcript', '')
        question = data.get('question', '')

        print(f"\n=== AI Question Request ===")
        print(f"Question: {question}")
        print(f"Transcript length: {len(transcript)} characters")
        print(f"Transcript preview: {transcript[:200]}...")
        print("===========================\n")

        if not transcript or not question:
            return jsonify({'error': 'Both transcript and question are required'}), 400

        if not ANTHROPIC_API_KEY:
            return jsonify({
                'error': 'Anthropic API key not configured. Please set ANTHROPIC_API_KEY in your .env file.'
            }), 500

        # Initialize Anthropic client
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

        # Create the prompt for Claude
        system_prompt = """You are a helpful tutor explaining educational video content.
Answer the student's question based on the video transcript provided.
The transcript may include timestamps showing what part of the video the student is currently watching.
Focus on the provided transcript segment, which shows recent content from where the student is in the video.
Be clear, concise, and encouraging. If the question cannot be answered from the transcript,
politely let the student know and offer to help with related topics from the video."""

        user_message = f"""Video Transcript (recent segment):
{transcript}

Student's Question: {question}

Please answer the student's question based on the video content above."""

        # Call Claude API
        message = client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": user_message}
            ],
            system=system_prompt
        )

        # Extract the response
        answer = message.content[0].text

        print(f"=== AI Response ===")
        print(f"Answer length: {len(answer)} characters")
        print(f"Answer preview: {answer[:200]}...")
        print("===================\n")

        return jsonify({
            'success': True,
            'answer': answer
        })

    except anthropic.AuthenticationError:
        return jsonify({
            'error': 'Invalid Anthropic API key. Please check your .env file.'
        }), 401

    except anthropic.RateLimitError:
        return jsonify({
            'error': 'Rate limit exceeded. Please try again in a moment.'
        }), 429

    except Exception as e:
        return jsonify({
            'error': f'An error occurred: {str(e)}'
        }), 500

if __name__ == '__main__':
    # Check if API key is set
    if not ANTHROPIC_API_KEY:
        print("WARNING: ANTHROPIC_API_KEY not found in environment variables.")
        print("Please create a .env file with your API key.")

    app.run(debug=True, port=5173)
