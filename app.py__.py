from flask import Flask, request, jsonify
import yt_dlp
import requests
import re

app = Flask(__name__)

def download_tiktok_video(url):
    # TikTok download logic using yt-dlp
    ydl_opts = {
        'format': 'best',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info['url']

@app.route('/download', methods=['POST'])
def download_video():
    data = request.json
    url = data.get('url')
    
    try:
        if 'tiktok.com' in url:
            download_url = download_tiktok_video(url)
        elif 'youtube.com' in url or 'youtu.be' in url:
            download_url = download_youtube_video(url)
        else:
            return jsonify({'success': False, 'error': 'Unsupported platform'})
        
        return jsonify({'success': True, 'downloadUrl': download_url})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)