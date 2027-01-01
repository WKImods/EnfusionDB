# Testing without Manual Work: practice page

> Compile an addon without opening the editor, let a small test addon play the game for you, and connect a
> second player on the same PC.

**Importance:** Useful · **Modding complexity:** Advanced · **Checked with:** game and tools 1.9.0.42 on Windows

> **Evidence tags:** `[game]` seen in a test run of the game or the tools, `[measured]` measured on files or screenshots,
> `[vanilla]` read from the extracted vanilla files. The number is the game version.

---

## 1. Compile without a window

```
ArmaReforgerWorkbenchSteamDiag.exe -wbModule=ResourceManager -wbsilent -gproj "<addon>\addon.gproj"
  -packAddon -packAddonDir "<temp folder>" -packAddonCacheDir "<temp folder>"
```

(one line) It compiles the scripts and packs the addon into the folder. Nothing is uploaded. A small script
addon takes about 5 seconds. `[game 1.9.0.42]`

- Without `-wbModule=ResourceManager` the pack switch is ignored. `[game 1.9.0.42]`
- The result is in `console.log` of the newest folder under `ArmaReforgerWorkbench\logs`. Search for `(E)` and `Can't compile`.
- Set a time limit in your script, and stop only the process you started yourself.

## 2. Let a test addon play

```
ArmaReforgerSteamDiag.exe -server <world.ent> -addonsDir "<folder 1>,<folder 2>" -addons <addon ids>
  -addr 127.0.0.1:<port> -profile "<own folder>" -window -noSound -noThrow
```

- Keep the tests in a **separate addon** that depends on your mod. It never ends up in the release.
- Give every run its own `-profile` folder. Your own settings and saves stay untouched.
- Start steps with `GetGame().GetCallqueue().CallLater(...)`, print one line per check, and close the game at the end.
- Pictures: `System.MakeScreenshot("$profile:name")` writes a BMP into the profile folder.
- Key presses without window focus: `SetActionValue(action, 1)` on the input manager. Blocked actions stay blocked,
  `IsActionActive` shows which ones are available.
- Own switches: `System.IsCLIParam("mytest")` reads `-mytest` from the command line.

`[game 1.9.0.42]`

## 3. A second player on one PC

Start a second game with `-client 127.0.0.1:<port>` and its own profile folder. `[game 1.9.0.42]`

- In a world **with** a game mode the second player is dropped, because both have the same identity.
- In a world **without** a game mode the connection stays, but the server streams nothing by itself. On the host:

```c
ObserversSystem observers = ObserversSystem.Cast(GetGame().GetWorld().FindSystem(ObserversSystem));
if (observers)
	observers.InsertObserverMP(identity, position[0], position[2], null);

RplComponent.EnableStreamingForConnection(identity, true);
```

`identity` is the client's `RplIdentity`. In the test the only client had 0.

- To let the client act, hand it a soldier on the host with `Give(identity)` on the `RplComponent` of that soldier. The
  client finds it with `IsOwner()`.

The test itself used the older `RplComponent.InsertMPObserver(identity, x, z)`. It still exists, but is marked
obsolete in favour of `ObserversSystem`. `[vanilla 1.9.0.42]` The new call is not tested here.

## 4. Traps

- **Same script path in two addons:** one file replaces the other completely. Use a prefix in folder and file names. `[game, seen before 1.9]`
- **New file not found in the game:** the addon's `resourceDatabase.rdb` is only updated when the Workbench has opened the addon. `[game 1.9.0.42]`
- **Access violation on delete:** a prefab spawned by path only, without its `{GUID}`, crashed the game on
  `TryDeleteItem`. With the GUID it did not. `[game 1.9.0.42]`
- **Static methods are not virtual**, not even in a `modded` class. Calls inside the original class keep using the original. `[game 1.9.0.42]`
- **Integer division:** store the result in an `int` first, before it goes into a `Vector(...)`. Otherwise it is
  calculated with decimals. `[game 1.9.0.42]`
- **Inventory tests need a player controller.** In a plain world without a game mode `GetPlayerController()` is null. `[game 1.9.0.42]`
- **Server config files** (`-config`) cannot be combined with `-addons`, so they cannot be tested offline this way. `[game 1.9.0.42]`
- **Moving soldiers:** use `Teleport(transform)` of `BaseGameEntity`. `[game 1.9.0.42]`

---

**Related:** [Scripting System](ScriptingSystem.md) · [Saved Loadouts](../18_Inventory/SavedLoadouts.md)

_Sources: own test runs with game and tools 1.9.0.42; vanilla `RplComponent.c`, `ObserversSystem.c`._
