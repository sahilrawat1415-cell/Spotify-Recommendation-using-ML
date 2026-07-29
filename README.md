# Spotify ML Recommender

A machine learning-powered web application that recommends Spotify tracks based on audio features. By analyzing a dataset of songs, this application clusters tracks with similar "vibes" and serves personalized recommendations through a clean, intuitive web interface.

## Live Demo
*https://spotify-recommendation-using-ml.onrender.com/*

## How It Works
1. **Data Processing:** The model utilizes a pre-clustered dataset (`spotify_clustered_data.csv`) where songs have been grouped using machine learning algorithms (via scikit-learn) based on their audio features (danceability, energy, acousticness, etc.).
2. **The Backend:** A Python web server built with **Flask** handles incoming search queries. 
3. **The Recommendation Engine:** When a user searches for a seed track, the model identifies the song's specific cluster. It then filters out the original artist and returns the top 5 most popular songs from that exact same vibe cluster.
4. **The Frontend:** A custom HTML/CSS interface styled with Spotify's brand colors allows users to easily input songs and view their generated recommendations dynamically.

## Tech Stack
* **Language:** Python 3
* **Web Framework:** Flask
* **Data Manipulation:** pandas
* **Machine Learning:** scikit-learn
* **Production Server:** Gunicorn
* **Deployment:** Render

## Author
**Sahil Rawat**
* B.Tech Information Technology student at GGSIPU.
* Developer with a technical focus on Python,ML,,the Flask framework, and web application deployment.