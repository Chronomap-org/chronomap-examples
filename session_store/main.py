"""Session store example.

TTL handles expiry for you — no separate cron job to sweep old sessions.
Also shows subscribe(), which fires only for one specific key instead of
every change in the store.

Run: python main.py
"""

import time

from chronomap import ChronoMap


def main() -> None:
    # Background thread sweeps expired sessions every 0.5s so they
    # disappear from len()/keys() even without anyone reading them.
    sessions = ChronoMap(enable_ttl_cleanup=True, ttl_cleanup_interval=0.5)

    # Watch one specific session for changes (e.g. to push a "you've been
    # logged in elsewhere" notification) without being spammed by every
    # other session's writes.
    watched_session = "session:alice"

    def on_alice_session_change(old, new, ts):
        print(f"  [watch] {watched_session} -> {new}")

    sessions.subscribe(watched_session, on_alice_session_change)

    sessions.put(watched_session, {"user_id": 1, "role": "admin"}, ttl=2)
    sessions.put("session:bob", {"user_id": 2, "role": "user"}, ttl=2)
    sessions.put("session:charlie", {"user_id": 3, "role": "user"}, ttl=10)

    print(f"Active sessions: {len(sessions)}")

    print("Updating alice's session (still watched)...")
    sessions.put(
        watched_session, {"user_id": 1, "role": "admin", "last_seen": "now"}, ttl=2
    )

    print(
        "Waiting for alice's and bob's sessions to expire (charlie's outlives them)..."
    )
    time.sleep(2.5)

    print(f"Active sessions after expiry: {len(sessions)}")
    print("Remaining:", list(sessions.keys()))
    print(
        "\nNote: no '[watch]' line printed for alice's expiry above — subscribe()/"
        "on_change() only fire on writes, not when the background TTL thread "
        "sweeps a key. If you need an eviction notification, poll `key in cm` "
        "or check `clean_expired_keys()`'s return value yourself."
    )


if __name__ == "__main__":
    main()
