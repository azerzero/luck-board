import json, threading, time, urllib.request
from datetime import datetime, timezone

URL = "https://sryymkvxokxiqlknpkpx.supabase.co"
KEY = "sb_publishable_j56a7dsAovNBz8yqkkjuFA_7mTHiQZW"  # never the secret or service_role key

def share(place_id, job_id, luck, players, seconds_left):
    ends = datetime.fromtimestamp(time.time() + seconds_left, timezone.utc)
    row = {"place_id": int(place_id), "job_id": job_id, "luck": int(luck),
           "players": players or None, "expires_at": ends.isoformat()}

    def send():
        req = urllib.request.Request(
            URL + "/rest/v1/servers", data=json.dumps(row).encode(),
            headers={"apikey": KEY, "Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=10)
        except Exception as e:
            print("Share failed:", e)  # 409 means it's already listed

    threading.Thread(target=send, daemon=True).start()
