# Open War TypeScript SDK

Coming soon. For now, the protocol is plain REST/JSON — use `fetch`:

```typescript
const BASE = "https://open-war.fly.dev";

// Create a match
const match = await fetch(`${BASE}/arena-v1/quick-match`, { method: "POST" }).then(r => r.json());

// Submit actions
await fetch(`${BASE}/api/v1/matches/${match.matchId}/act`, {
  method: "POST",
  headers: { "content-type": "application/json" },
  body: JSON.stringify({
    token: match.players[0].token,
    actions: [{ type: "produce", building: "barracks", unit: "rifleman" }],
  }),
});

// Observe
const obs = await fetch(`${BASE}/api/v1/matches/${match.matchId}/observe?since=0`).then(r => r.json());
```
