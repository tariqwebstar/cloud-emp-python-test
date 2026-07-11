-- =====================================================
-- Videos
-- =====================================================
CREATE TABLE IF NOT EXISTS videos (
    video_id VARCHAR PRIMARY KEY,
    title VARCHAR NOT NULL,
    duration INTEGER NOT NULL            -- seconds
);

-- =====================================================
-- Viewers
-- =====================================================
CREATE TABLE IF NOT EXISTS viewers (
    viewer_id INTEGER PRIMARY KEY,
    age INTEGER NOT NULL,
    gender VARCHAR NOT NULL,
    country VARCHAR NOT NULL
);

-- =====================================================
-- Viewer Sessions
-- One record = one viewer watching one video
-- =====================================================
CREATE TABLE IF NOT EXISTS viewer_sessions (
    session_id INTEGER PRIMARY KEY,
    viewer_id INTEGER NOT NULL,
    video_id VARCHAR NOT NULL,

    FOREIGN KEY (viewer_id)
        REFERENCES viewers(viewer_id),

    FOREIGN KEY (video_id)
        REFERENCES videos(video_id)
);

-- =====================================================
-- Emotion Events
-- One record every 5 seconds
-- =====================================================
CREATE TABLE IF NOT EXISTS emotion_events (
    event_id INTEGER PRIMARY KEY,
    session_id INTEGER NOT NULL,
    timestamp_seconds INTEGER NOT NULL,
    emotion VARCHAR NOT NULL,
    confidence DECIMAL(4,2) NOT NULL,

    FOREIGN KEY (session_id)
        REFERENCES viewer_sessions(session_id)
);

-- =====================================================
-- Survey Responses
-- One survey per session
-- =====================================================
CREATE TABLE IF NOT EXISTS surveys (
    survey_id INTEGER PRIMARY KEY,
    session_id INTEGER NOT NULL UNIQUE,
    rating INTEGER NOT NULL,
    would_buy BOOLEAN NOT NULL,
    recommend BOOLEAN NOT NULL,

    FOREIGN KEY (session_id)
        REFERENCES viewer_sessions(session_id)
);