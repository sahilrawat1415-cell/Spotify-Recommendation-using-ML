from flask import Flask, request, jsonify
import pandas as pd

app = Flask(__name__)

# 1. Load the dataset globally when the server spins up
try:
    df = pd.read_csv('spotify_clustered_data.csv')
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("Error: Ensure 'spotify_clustered_data.csv' is in the same directory.")
    df = None
# 2. The Home Route (Now with an HTML UI)
@app.route('/', methods=['GET'])
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Spotify Recommender</title>
        <style>
            body { font-family: Arial, sans-serif; text-align: center; margin-top: 50px; background-color: #191414; color: white; }
            h1 { color: #1DB954; }
            input[type="text"] { padding: 12px; width: 300px; border-radius: 20px; border: none; outline: none; margin-bottom: 20px; font-size: 16px; }
            button { padding: 12px 24px; background-color: #1DB954; color: white; border: none; border-radius: 20px; font-weight: bold; cursor: pointer; font-size: 16px; }
            button:hover { background-color: #1ed760; }
        </style>
    </head>
    <body>
        <h1>🎵 Spotify ML Recommender</h1>
        <p>Type a song you like, and our machine learning model will recommend 5 similar tracks!</p>
        
        <!-- This form automatically sends the input to your /recommend endpoint -->
        <form action="/recommend" method="GET">
            <input type="text" name="song" placeholder="Enter a song name (e.g., Yellow)" required>
            <br>
            <button type="submit">Get Recommendations</button>
        </form>
    </body>
    </html>
    """
# 3. The Recommendation Route (Now rendering HTML)
@app.route('/recommend', methods=['GET'])
def recommend():
    if df is None:
        return "<h1>Error: Database not initialized</h1>", 500

    song_query = request.args.get('song')
    
    if not song_query:
        return "<h1>Error: Please provide a song name</h1>", 400

    try:
        # ML Logic: Find the seed song and its cluster
        song_data = df[df['track_name'].str.contains(song_query, case=False, na=False)].iloc[0]
        target_cluster = int(song_data['cluster_vibe'])
        artist_name = song_data['artists']
        seed_track_name = song_data['track_name']

        # ML Logic: Filter for recommendations
        recommendations = df[(df['cluster_vibe'] == target_cluster) & 
                             (df['artists'] != artist_name)]
        top_recs = recommendations.sort_values(by='popularity', ascending=False).head(5)

        # UI Logic: Build the HTML response dynamically
        html_response = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Your Recommendations</title>
            <style>
                body {{ font-family: Arial, sans-serif; text-align: center; margin-top: 50px; background-color: #191414; color: white; }}
                h1 {{ color: #1DB954; }}
                .track-card {{ background-color: #282828; padding: 15px; margin: 10px auto; width: 350px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.2); }}
                .track-title {{ font-size: 18px; font-weight: bold; margin-bottom: 5px; }}
                .track-artist {{ color: #b3b3b3; font-size: 14px; }}
                .back-btn {{ display: inline-block; margin-top: 30px; padding: 10px 20px; background-color: white; color: black; text-decoration: none; border-radius: 20px; font-weight: bold; }}
                .back-btn:hover {{ background-color: #e6e6e6; }}
            </style>
        </head>
        <body>
            <h1>🎵 Your Perfect Matches</h1>
            <p>Because you liked <b>{seed_track_name}</b> by {artist_name}</p>
            <p style="color: #b3b3b3; margin-bottom: 30px;">Identified as Cluster {target_cluster}</p>
        """

        # Loop through the ML results and create a card for each song
        for index, row in top_recs.iterrows():
            html_response += f"""
            <div class="track-card">
                <div class="track-title">{row['track_name']}</div>
                <div class="track-artist">{row['artists']} • Popularity: {int(row['popularity'])}</div>
            </div>
            """

        # Add the back button and close the HTML
        html_response += """
            <a href="/" class="back-btn">Search Another Song</a>
        </body>
        </html>
        """

        return html_response

    except IndexError:
        return f"""
        <body style="background-color: #191414; color: white; text-align: center; font-family: Arial; margin-top: 50px;">
            <h1 style="color: red;">Song Not Found</h1>
            <p>We couldn't find '{song_query}' in the dataset. Try another track!</p>
            <a href="/" style="color: #1DB954;">Go Back</a>
        </body>
        """



if __name__ == '__main__':
    # Run the app locally on port 5000
    app.run(debug=True, port=5000)