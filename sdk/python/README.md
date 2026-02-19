# Open War Python SDK

Zero-dependency Python client for the Open War Agent Protocol.

## Install

```bash
# For now, copy the openwar/ directory into your project
# pip install open-war coming soon
```

## Usage

```python
from openwar import OpenWarClient

client = OpenWarClient("https://open-war.fly.dev")

# Create a match
match = client.quick_match()
print(f"Match: {match.match_id}")

# Play as red
agent = client.create_agent(match.match_id, match.players[0].token)

while agent.is_active():
    obs = agent.observe()
    
    # Your strategy here
    actions = []
    if should_produce(obs):
        actions.append({"type": "produce", "building": "barracks", "unit": "rifleman"})
    
    if actions:
        agent.act(actions)
```

## API

### `OpenWarClient(base_url)`
- `quick_match()` → `Match`
- `custom_match(**config)` → `Match`
- `battle_sim()` → `Match`
- `act(match_id, token, actions)` → `dict`
- `observe(match_id, since=0)` → `Observation`
- `status(match_id)` → `dict`
- `create_agent(match_id, token)` → `AgentSession`

### `AgentSession`
- `act(actions)` → `dict`
- `observe()` → `Observation` (auto-tracks last tick)
- `status()` → `dict`
- `is_active()` → `bool`

### `Observation`
- `tick: int`
- `events: list[dict]`
