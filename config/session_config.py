# config/session_config.py
from google.adk.sessions import DatabaseSessionService

db_url = "sqlite:///agent_sessions.db"  # Persistent session DB
session_service = DatabaseSessionService(db_url=db_url)