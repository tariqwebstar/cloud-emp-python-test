import random
import pandas as pd
import os
from config import EMOTION_TIMELINES, VIDEOS, COUNTRIES, GENDERS

RANDOM_SEED = 42
VIEWER_COUNT = 250
MIN_VIDEOS_PER_VIEWER = 2
MAX_VIDEOS_PER_VIEWER = 5

def generate_videos():
    return VIDEOS

def generate_viewers():
    countries = COUNTRIES
    genders = GENDERS

    viewers = []
    for viewer_id in range(1, VIEWER_COUNT + 1):
        viewers.append({
            "viewer_id": viewer_id,
            "age": random.randint(18, 65),
            "gender": random.choice(genders),
            "country": random.choice(countries)
    })

    return viewers

def generate_sessions(videos, viewers):
    sessions = []
    session_id = 1
    for viewer in viewers:
        watched_count = random.randint(
            MIN_VIDEOS_PER_VIEWER,
            min(MAX_VIDEOS_PER_VIEWER, len(videos))
        )
        watched_videos = random.sample(videos, watched_count)

        for video in watched_videos:
            sessions.append({
                "session_id": session_id,
                "viewer_id": viewer["viewer_id"],
                "video_id": video["video_id"]
            })
            session_id += 1
    
    return sessions


def generate_emotion_events(sessions):
    emotion_events = []
    event_id = 1
    for session in sessions:
        timeline = EMOTION_TIMELINES[session["video_id"]]
        timestamp = 0

        for emotion in timeline:
            emotion_events.append({
                "event_id": event_id,
                "session_id": session["session_id"],
                "timestamp_seconds": timestamp,
                "emotion": emotion,
                "confidence": round(random.uniform(0.80, 0.99), 2)

            })
            event_id += 1
            timestamp += 5
    
    return emotion_events


def generate_surveys(sessions, emotion_events):
    surveys = []
    survey_id = 1
    for session in sessions:
        events = [
            e
            for e in emotion_events
            if e["session_id"] == session["session_id"]
        ]
        happy_count = sum(
            1
            for e in events
            if e["emotion"] == "Happy"
        )
        if happy_count >= 3:
            rating = random.randint(8, 10)

        elif happy_count >= 1:
            rating = random.randint(5, 7)

        else:
            rating = random.randint(1, 4)

        surveys.append({
            "survey_id": survey_id,
            "session_id": session["session_id"],
            "rating": rating,
            "would_buy": rating >= 7,
            "recommend": rating >= 8
        })
        survey_id += 1
    
    return surveys

def save_csv(videos, viewers, sessions, emotion_events, surveys):
    os.makedirs("data", exist_ok=True)

    videos_df = pd.DataFrame(videos)
    viewers_df = pd.DataFrame(viewers)
    sessions_df = pd.DataFrame(sessions)
    emotion_events_df = pd.DataFrame(emotion_events)
    surveys_df = pd.DataFrame(surveys)

    videos_df.to_csv("data/videos.csv", index=False)
    viewers_df.to_csv("data/viewers.csv", index=False)
    sessions_df.to_csv("data/viewer_sessions.csv", index=False)
    emotion_events_df.to_csv("data/emotion_events.csv", index=False)
    surveys_df.to_csv("data/surveys.csv", index=False)

def main():
    random.seed(RANDOM_SEED)

    videos = generate_videos()
    viewers = generate_viewers()
    sessions = generate_sessions(videos, viewers)
    emotion_events = generate_emotion_events(sessions)
    surveys = generate_surveys(sessions, emotion_events)

    save_csv(videos, viewers, sessions, emotion_events, surveys)
    print("CSV files generated successfully!")
    #print(json.dumps(surveys, indent=4))

if __name__ == "__main__":
    main()