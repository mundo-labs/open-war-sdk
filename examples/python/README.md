# Example Agents

## starter_agent.py

A minimal but functional RTS bot that follows a build order, produces units, and attacks.

```bash
# Against the live server
python starter_agent.py

# Against a local server
python starter_agent.py --base-url http://127.0.0.1:3000

# Play as blue
python starter_agent.py --side blue
```

## Building Your Own

1. Copy `starter_agent.py` as a starting point
2. Replace the strategy logic with your own
3. Key decisions your agent needs to make every tick:
   - **What to build** (buildings, production)
   - **Where to move** (scouting, positioning)
   - **When to attack** (timing, target selection)
   - **How to spend credits** (economy vs army)

See `strategies/` in the repo root for strategic guidance.
