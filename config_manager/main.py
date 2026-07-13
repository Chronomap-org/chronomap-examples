"""Config manager example.

Shows the pattern this project actually gets used for most often: a
config store where every change is logged automatically, and a risky
change can be rolled back if a health check fails afterward.

Run: python main.py
"""

from chronomap import ChronoMap


def health_check(config: dict) -> bool:
    """Pretend health check: refuse configs with zero connections."""
    return config.get("max_connections", 0) > 0


def main() -> None:
    config = ChronoMap(max_history=100)

    # Every change gets logged automatically, no separate audit table needed.
    audit_log = []
    config.on_change(
        lambda key, old, new, ts: audit_log.append(f"{key}: {old!r} -> {new!r}")
    )

    config["app.timeout"] = 30
    config["app.max_connections"] = 100
    print("Initial config:", config.latest())

    # Bad deploy: someone sets max_connections to 0.
    try:
        with config.snapshot_context():
            config["app.max_connections"] = 0
            print("Applied risky change:", config.latest())

            if not health_check(config.latest()):
                raise RuntimeError("Health check failed: max_connections must be > 0")
    except RuntimeError as exc:
        print(f"Deploy rejected ({exc}) — snapshot_context already rolled it back.")

    # snapshot_context() rolled this back automatically on the exception above.
    print("After rollback:      ", config.latest())

    print("\nAudit trail:")
    for entry in audit_log:
        print(" ", entry)

    print("\nFull history for app.timeout:", config.history("app.timeout"))


if __name__ == "__main__":
    main()
