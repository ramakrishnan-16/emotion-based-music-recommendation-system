from yt_dlp import YoutubeDL

EMOTION_GENRE = {
    "anger": "rock music",
    "disgust": "metal music",
    "fear": "ambient music",
    "joy": "pop music",
    "neutral": "acoustic music",
    "sadness": "blues music",
    "surprise": "electronic music",
    "motivational": "motivational songs",
    "devotional": "devotional songs",
    "love": "romantic songs",
    "calm": "soothing music",
    "party": "party songs",
    "relax": "relaxing music"
}

def get_music_for_emotion(emotion, language="English", limit=5):
    genre = EMOTION_GENRE.get(emotion.lower(), "pop music")
    search_query = f"{genre} {language} song"

    ydl_opts = {
        'quiet': True,
        'skip_download': True,
        'extract_flat': True
    }

    tracks = []
    with YoutubeDL(ydl_opts) as ydl:
        results = ydl.extract_info(f"ytsearch{limit}:{search_query}", download=False)['entries']
        for item in results:
            tracks.append({
                "name": item['title'],
                "url": f"https://www.youtube.com/watch?v={item['id']}",
                "author": item.get('uploader', 'Unknown')
            })
    return tracks