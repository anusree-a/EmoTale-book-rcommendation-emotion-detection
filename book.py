import pandas as pd

# Sample book data - replace this with your actual book dataset
books_data = [
    {"title": "The Romantic Getaway", "genre": "Romance"},
    {"title": "Love in Paris", "genre": "Romance"},
    {"title": "Adventure Island", "genre": "Adventure"},
    {"title": "The Great Adventure", "genre": "Adventure"},
    {"title": "Laugh Out Loud", "genre": "Humor"},
    {"title": "Comedy Central", "genre": "Humor"},
    {"title": "Self Help Guide", "genre": "Self Help"},
    {"title": "Motivational Stories", "genre": "Motivational"},
    {"title": "Poetry Collection", "genre": "Poetry"},
    {"title": "Thriller Night", "genre": "Thriller"},
    {"title": "Drama Queen", "genre": "Drama"},
    {"title": "Spiritual Journey", "genre": "Spiritual"},
    {"title": "Fantasy World", "genre": "Fantasy"},
    {"title": "Mystery of the Lake", "genre": "Mystery"},
    {"title": "Sci-Fi Adventures", "genre": "Sci-Fi"},
    {"title": "Classic Tales", "genre": "Classics"},
    {"title": "Fiction Stories", "genre": "Fiction"},
    {"title": "Romantic Poetry", "genre": "Romance"},
    {"title": "Mystery Thriller", "genre": "Mystery"},
    {"title": "Spiritual Awakening", "genre": "Spiritual"},
]

books = pd.DataFrame(books_data)

def detect_emotion(user_input):
    user_input = user_input.lower()
    if "happy" in user_input or "excited" in user_input or "joy" in user_input:
        return "joy"
    elif "sad" in user_input or "lonely" in user_input or "down" in user_input:
        return "sadness"
    elif "angry" in user_input or "annoyed" in user_input or "mad" in user_input:
        return "anger"
    elif "afraid" in user_input or "anxious" in user_input or "scared" in user_input:
        return "fear"
    elif "love" in user_input or "romantic" in user_input:
        return "love"
    elif "surprised" in user_input or "shocked" in user_input:
        return "surprise"
    else:
        return "neutral"
    

emotion_to_genre = {
    'joy': ['Romance', 'Adventure', 'Humor'],
    'sadness': ['Motivational', 'Poetry', 'Self Help'],
    'anger': ['Thriller', 'Drama'],
    'fear': ['Spiritual', 'Fantasy'],
    'love': ['Romance', 'Poetry'],
    'surprise': ['Mystery', 'Sci-Fi'],
    'neutral': ['Classics', 'Fiction']
}


def recommend_books(emotion, num=5):
    genres = emotion_to_genre.get(emotion.lower(), ['Fiction'])
    recommendations = []

    for genre in genres:
        # Filter books by genre
        matching_books = books[books['genre'].str.contains(genre, case=False, na=False)]
        if len(matching_books) > 0:
            # Sample up to 2 books per genre
            sample_size = min(len(matching_books), 2)
            recommendations.extend(matching_books.sample(sample_size).to_dict('records'))
    
    # If we don't have enough recommendations, add random books
    if len(recommendations) < num:
        remaining = num - len(recommendations)
        additional = books.sample(min(remaining, len(books))).to_dict('records')
        recommendations.extend(additional)

    return recommendations[:num]