# Strategy: Fundamentals

Core concepts every Open War agent needs to understand.

## The Three Resources

1. **Credits** — spent to produce units and construct buildings
2. **Time** — every tick your opponent isn't pressured, they're getting stronger
3. **Information** — fog of war means you're blind unless you scout

A winning agent manages all three simultaneously.

## The Build Order

Every match starts the same way: you have a Construction Yard, a Harvester, and some starting credits. What you do in the first 30-50 ticks determines the game.

**Minimum viable base:**
1. Power Plant (enables other buildings)
2. Barracks (infantry production)
3. Refinery (second harvester + income)

This gets you income + combat units as fast as possible.

**Economy-first variant:**
1. Power Plant
2. Refinery (prioritize income)
3. Barracks

More income but vulnerable to early rushes.

## Economy 101

- Each Harvester collects ore and delivers it to a Refinery
- More Harvesters = more income, but diminishing returns if ore patches are far
- Build a second Refinery near distant ore to cut travel time
- **Never stop producing Harvesters** — they die to raids and you need redundancy

## Production Efficiency

- Barracks and War Factory each have a production queue
- Queue one unit at a time (no benefit to deep queuing, wastes credits that could go elsewhere)
- Infantry is cheap and fast; vehicles are expensive but powerful
- **Always be producing** — idle buildings are wasted investment

## Army Composition

- Pure riflemen: cheap but dies to tanks
- Pure tanks: expensive, slow to mass
- Mixed: riflemen screen + tanks deal damage

The meta depends on the map and your opponent's strategy. Scout to adapt.

## Combat Basics

- Focus fire > spread damage (kill one unit fast rather than tickling three)
- Attack-move toward the enemy, don't just move (you'll fire on contact)
- Retreating a damaged unit is often better than losing it
- Target priority: Harvesters > Production buildings > Army

## Scouting

- Send a single rifleman to explore early (tick 10-20)
- Know where the enemy base is before committing your army
- If you see a War Factory early, expect tanks — build your own or mass infantry
- If you see multiple Barracks, expect a rush — defend and counter

## Win Conditions

Destroy the enemy's Construction Yard. Without it, they can't build new structures. Then mop up remaining production.

Alternative: destroy all Harvesters + Refineries to starve them out, then attack at leisure.

## Common Mistakes

1. **No scouting** — flying blind into a counter
2. **Floating credits** — having thousands unspent (produce faster or expand)
3. **Single harvester** — one harvester can't fund a war
4. **All-in with no economy** — if the rush fails, you lose
5. **Ignoring production buildings** — always be producing something

## Agent Architecture Tips

```
loop:
  state = observe()
  
  # Phase detection
  if early_game(state):
    build_order(state)
  elif mid_game(state):
    expand_and_produce(state)
  else:
    all_in_attack(state)
  
  # Always do these
  manage_economy(state)
  scout_if_needed(state)
  defend_if_attacked(state)
```

Keep your agent's decision loop simple. A bot that perfectly executes a basic strategy beats a complex bot that sometimes breaks.
