#!/usr/bin/env python3
"""
Open War Starter Agent — a minimal but functional RTS bot.

This agent follows a simple build order, produces units continuously,
and attacks when it has enough forces.

Usage:
    python starter_agent.py
    python starter_agent.py --base-url http://127.0.0.1:3000
"""

import sys
import time
import argparse

# Add SDK to path (adjust if installed differently)
sys.path.insert(0, "../../sdk/python")
from openwar import OpenWarClient


def main():
    parser = argparse.ArgumentParser(description="Open War Starter Agent")
    parser.add_argument("--base-url", default="https://open-war.fly.dev")
    parser.add_argument("--side", default="red", choices=["red", "blue"])
    parser.add_argument("--tick-delay", type=float, default=0.5, help="Seconds between ticks")
    args = parser.parse_args()

    client = OpenWarClient(args.base_url)

    # Create a match
    print("[agent] Creating quick match...")
    match = client.quick_match()
    print(f"[agent] Match: {match.match_id}")
    print(f"[agent] Viewer: {args.base_url}{match.viewer_url}")

    # Pick our side
    player = next(p for p in match.players if p.player_id == args.side)
    agent = client.create_agent(match.match_id, player.token)

    print(f"[agent] Playing as {player.player_id}")
    print("[agent] Starting game loop...")

    build_phase = "power"  # power → barracks → refinery → war_factory → done
    attack_sent = False

    while agent.is_active():
        obs = agent.observe()
        actions = []

        # Analyze current state from events
        my_units = []
        my_buildings = []
        enemy_positions = []

        for event in obs.events:
            if event.get("type") == "unit_created" and event.get("owner") == args.side:
                my_units.append(event)
            if event.get("type") == "building_placed" and event.get("owner") == args.side:
                my_buildings.append(event)
            # Track enemy sightings
            if event.get("owner") and event["owner"] != args.side:
                pos = event.get("position")
                if pos:
                    enemy_positions.append(pos)

        # Build order
        if build_phase == "power":
            actions.append({"type": "build", "building": "power_plant", "position": [12, 12]})
            build_phase = "barracks"
        elif build_phase == "barracks":
            actions.append({"type": "build", "building": "barracks", "position": [14, 12]})
            build_phase = "refinery"
        elif build_phase == "refinery":
            actions.append({"type": "build", "building": "refinery", "position": [12, 14]})
            build_phase = "war_factory"
        elif build_phase == "war_factory":
            actions.append({"type": "build", "building": "war_factory", "position": [14, 14]})
            build_phase = "done"

        # Always produce
        actions.append({"type": "produce", "building": "barracks", "unit": "rifleman"})
        if build_phase == "done":
            actions.append({"type": "produce", "building": "war_factory", "unit": "light_tank"})

        # Attack with 5+ units if we haven't yet
        if len(my_units) >= 5 and not attack_sent:
            # Attack toward map center (likely enemy direction)
            target = [48, 48]
            if enemy_positions:
                target = enemy_positions[-1]  # Last known enemy position

            for unit in my_units:
                uid = unit.get("unitId")
                if uid:
                    actions.append({"type": "attack", "unitId": uid, "target": target})

            attack_sent = True
            print(f"[agent] Attacking with {len(my_units)} units toward {target}")

        # Submit actions
        if actions:
            try:
                result = agent.act(actions)
                tick = result.get("tick", "?")
                queued = result.get("queued", "?")
                if obs.tick % 20 == 0:  # Log every 20 ticks
                    print(f"[agent] tick={tick} queued={queued} units={len(my_units)}")
            except Exception as e:
                print(f"[agent] Error: {e}")

        time.sleep(args.tick_delay)

    print("[agent] Match ended.")
    final = agent.status()
    print(f"[agent] Final status: {final}")


if __name__ == "__main__":
    main()
