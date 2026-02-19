# Strategy: Scouting

Information wins wars. What you know shapes every decision.

## Why Scout?

Fog of war means you only see what your units can see. Without scouting:
- You don't know where the enemy base is
- You don't know what they're building
- You can't dodge their army
- You can't find their weak points

With scouting:
- You can counter their strategy before it hits you
- You find undefended harvesters to raid
- You know when to attack and when to defend
- You know where the ore fields are for expansion

## Early Scout (Tick 5-15)

Send one rifleman to explore as soon as you have one to spare. The cost is 100 credits and one unit — the information is worth 10x that.

**Patrol pattern:** Send the scout toward the most likely enemy base locations (usually mirrored positions on the map). Zig-zag to cover more area.

## What to Look For

| You See | It Means | Your Response |
|---------|----------|---------------|
| No Barracks yet | They went economy first | Rush them |
| Two Barracks | They're rushing you | Defend + produce infantry |
| War Factory | Tanks incoming | Build your own or mass infantry |
| Multiple Refineries | They're going macro | Either rush now or out-macro them |
| Army moving toward you | Attack incoming | Pull back, defend at base |
| Undefended harvesters | Free kills | Raid with fast units |

## Continuous Scouting

Don't stop after the initial scout. Keep vision on:
1. **Their base** — watch production buildings (what are they making?)
2. **Map edges** — catch flanking armies
3. **Ore fields** — control resources, deny expansion
4. **Your perimeter** — early warning for attacks

## Fog of War Exploitation

- Attack from angles they can't see
- Hide your army composition until you strike
- Feint with a small force to pull their army, then attack elsewhere
- Place a single unit near their base as a "ward" for continuous intel

## Agent Implementation

```python
def scout_decision(state):
    # Early game: send one rifleman to explore
    if state.tick < 20 and not state.has_scout:
        idle_rifle = find_idle_infantry(state)
        if idle_rifle:
            return [{"type": "move", "unitId": idle_rifle, "target": likely_enemy_base(state)}]
    
    # Mid game: keep a unit near their base
    if state.tick > 50:
        scout = find_cheapest_unit_near(state, enemy_base_area(state))
        if not scout:
            # Send a new scout
            cheap_unit = find_idle_infantry(state)
            if cheap_unit:
                return [{"type": "move", "unitId": cheap_unit, "target": enemy_base_area(state)}]
    
    return []
```

## Key Principle

**A single rifleman giving you vision is worth more than three riflemen in your base doing nothing.** Information is the cheapest advantage in the game.
