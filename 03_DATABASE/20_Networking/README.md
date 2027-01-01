# 20 — Networking (Replication)

> How state stays consistent across a multiplayer session: a **server-authoritative** model where
> entities carry an **`RplComponent`**, fields replicate via `[RplProp]`, and actions cross the wire
> via `[RplRpc]`. `RplComponent` is part of **12,800** of the 19,573 vanilla prefabs in 1.9.0.42.
> 1,837 of them name it themselves, the others inherit it.

> **Deep-dive subpage:** [Networking & Replication](Replication.md) ✅ — server authority, `RplComponent`
> identity/node, `[RplProp]`+RPCs, movement replication (`Nwk*MovementComponent` family + producer/consumer
> systems), replication-state override, official `RplExample*` demos.

**Importance:** Critical · **Modding complexity:** Advanced→Expert · **Learning difficulty:** High
**Performance impact:** high (bandwidth, tick) · **Depends on:** [05 Components](../05_Components/),
[06 Scripts](../06_Scripts/) · **Touches:** every gameplay system.

---

## What it is
Enfusion's replication layer keeps the **server** authoritative and mirrors relevant state to
**clients**. Networked entities carry an **`RplComponent`** (the replication identity); scripts mark
replicated data with **`[RplProp]`** and remote calls with **`[RplRpc]`**.

## Why it exists
- **Cheat-resistance & consistency:** the server owns truth; clients render a replicated view.
- **Efficiency:** only marked state/relevant entities replicate, scoped by proximity/ownership.

## How it works

### Server authority
Gameplay entities are created and simulated on the **server**; clients receive updates. Client input
becomes **requests** to the server, not direct state changes. Never mutate shared state on a client
and expect it to stick — route it through the server.

### `RplComponent`
The component that gives an entity a network identity and makes it replicable. Its absence means an
entity is **local-only** — the classic bug when custom entities don't sync. (12,800 vanilla prefabs
carry it — weapons, vehicles, characters, dynamic props.)

### Replicated properties & RPCs (script)
- **`[RplProp()]`** on a member → the engine syncs its value (with optional on-change callbacks).
- **`[RplRpc(RplChannel.Reliable/Unreliable, RplRcver.Server/Broadcast/Owner)]`** on a method +
  `Rpc(func, args)` → invoke it across the network (e.g. `Rpc_AddBloodToBayonet` in
  [05 Components](../05_Components/)). Channels choose reliability; receiver chooses direction.
- Ownership/role checks gate who may act; the `Rpl*` classes (`RplComponent`, before-inject/extract
  hooks, examples) implement the plumbing.

### Relevancy & bandwidth
The engine scopes replication (proximity/streaming) so distant entities cost less. Frequent `[RplProp]`
churn and broadcast RPCs are the main bandwidth sinks.

## Typical modding workflow
1. Ensure networked entities have an **`RplComponent`**.
2. Mark synced fields **`[RplProp]`**; drive changes on the **server**.
3. For client→server actions use **`[RplRpc]`** to the server; for effects use broadcast RPCs.
4. Guard writes with ownership/authority checks; test with a hosted/dedicated session.

## Engine limitations / notes
- **No `RplComponent` = no replication** — the first thing to check when something desyncs.
- Client-side writes to replicated state are ignored/overwritten — always go server-authoritative.
- Choose RPC **channel** wisely (reliable vs unreliable) and minimise broadcast frequency.
- Prediction/interpolation is limited — design for server latency.

## Can it be safely modified? / Inheritance preferred?
Add replication to your **own** components (`[RplProp]`/`[RplRpc]`); extend vanilla via `modded`
carefully (load-order + authority aware). Don't bypass the authority model.

## Real vanilla example
`Rifle_Base`/vehicles/characters carry `RplComponent`; `SCR_BayonetComponent`
([05 Components](../05_Components/)) uses a `[RplRpc(Reliable, Broadcast)]` to sync a visual change —
the minimal shape of correct replicated gameplay.

---
_Sources: `02_INDEX\catalog.db` (RplComponent usage, `Rpl*` classes); `SCR_BayonetComponent.c` RPC._
