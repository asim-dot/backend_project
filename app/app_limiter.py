from .state import rate_limit_store
from datetime import datetime, timedelta
from fastapi import HTTPException

def check_rate_limit(user_id: str):
    limit = 5
    window_seconds = 60

    now = datetime.utcnow()

    timestamps = rate_limit_store.get(user_id, [])

    timestamps = [
        ts for ts in timestamps
        if now - ts < timedelta(seconds=window_seconds)
    ]

    if len(timestamps) >= limit:
        raise HTTPException(status_code=429, detail= 'Too many requests.')
    
    timestamps.append(now)
    rate_limit_store[user_id] = timestamps