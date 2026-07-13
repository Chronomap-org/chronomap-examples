"""Audit log / event sourcing example.

on_change() turns every write into an event automatically, get_or_set()
gives you idempotent "create if missing" without a race, and diff()
compares two points in time without you having to write the comparison
logic yourself.

Run: python main.py
"""

from chronomap import ChronoMap


def main() -> None:
    users = ChronoMap()
    events = []

    def record_event(key, old, new, ts):
        action = "created" if old is None else "updated"
        events.append({"key": key, "action": action, "old": old, "new": new})

    users.on_change(record_event)

    # get_or_set: create-if-missing without a manual "if key not in cm" check
    # (and without a race between the check and the write, since it's one
    # locked operation).
    alice = users.get_or_set("user:1", lambda: {"name": "Alice", "role": "user"})
    print("Created (or fetched existing):", alice)

    # Calling it again for the same key is a no-op — the factory doesn't
    # even run a second time.
    alice_again = users.get_or_set("user:1", lambda: {"name": "Alice", "role": "user"})
    assert alice_again == alice

    # A snapshot of "before" state for later comparison.
    before_promotion = users.snapshot()

    users["user:1"] = {"name": "Alice", "role": "admin"}  # promoted
    users["user:2"] = {"name": "Bob", "role": "user"}  # new user

    changed_keys = users.diff(before_promotion)
    print(f"\nChanged since snapshot: {sorted(changed_keys)}")

    detailed = users.diff_detailed(before_promotion)
    print("Detailed diff (key, before, after):")
    for key, before_val, after_val in detailed:
        print(f"  {key}: {before_val} -> {after_val}")

    print("\nFull event log:")
    for event in events:
        print(f"  [{event['action']}] {event['key']}: {event['new']}")


if __name__ == "__main__":
    main()
