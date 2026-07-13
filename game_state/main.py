"""Game state example.

snapshot()/rollback() as a checkpoint system, max_history as a bounded
replay buffer, and merge() for combining state from two sources (e.g.
a co-op session reconciling two players' local state after a
reconnect).

Run: python main.py
"""

from chronomap import ChronoMap


def main() -> None:
    # Keep the last 50 positions per key as a replay buffer — old frames
    # get dropped automatically instead of growing forever.
    game = ChronoMap(max_history=50)

    game["player:health"] = 100
    game["player:position"] = {"x": 0, "y": 0}

    checkpoint = game.snapshot()
    print("Checkpoint saved. Health:", game["player:health"])

    # Player takes damage and moves during a risky fight.
    game["player:health"] = 40
    game["player:position"] = {"x": 15, "y": 8}
    game["player:inventory"] = ["sword", "shield"]
    print("Mid-fight state:", game.latest())

    print("\nForcing a 'player died' scenario to demonstrate rollback:")
    game["player:health"] = 0
    if game["player:health"] <= 0:
        game.rollback(checkpoint)
        print("Rolled back to checkpoint. State:", game.latest())

    # Co-op reconciliation: two players' local state merged back together
    # after a network split, newest write per key wins by timestamp.
    print("\nCo-op reconciliation after a reconnect:")
    player_a_state = ChronoMap()
    player_b_state = ChronoMap()

    player_a_state.put("shared:boss_health", 80, timestamp=100)
    player_b_state.put("shared:boss_health", 65, timestamp=200)  # B's hits landed later

    player_a_state.merge(player_b_state, strategy="timestamp")
    print("Merged boss health history:", player_a_state.history("shared:boss_health"))
    print("Current boss health after merge:", player_a_state["shared:boss_health"])


if __name__ == "__main__":
    main()
