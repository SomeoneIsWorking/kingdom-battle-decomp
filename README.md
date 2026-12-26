# Mario + Rabbids Kingdom Battle decomp

Reverse engineering of **Mario + Rabbids Kingdom Battle** (Nintendo Switch, update 1.9.589692): a symbol map, notes on how
the game works, and the tools that produced them. No matched C yet.

[Sparks of Hope: Revamped](https://github.com/SomeoneIsWorking/sparks-of-hope-revamped), a PC port of both games, uses these findings.

## Bring your own game

No game bytes are committed here. The tools take the unpacked `main` module and the files of the player's own copy, identified in
[docs/prior-art.md](docs/prior-art.md); the module's segments are laid out from address 0, as the console loads them. The data archive
(`moria/sdf/nx/data`) has the format of the later game's: `tools/archive.py` of
[sparks-of-hope-decomp](https://github.com/SomeoneIsWorking/sparks-of-hope-decomp) lists it and writes files from it.

## Progress

| module | functions | in matched C | named | described by a note |
|---|---|---|---|---|
| `main` | 130,671 | 0 (0%) | 27 (0.0207%) | 18 (0.0138%) |

## Layout

| path | what |
|---|---|
| `config/symbols/kingdom_battle.txt` | the symbol map: name, address in `main`, type, note (splat's `symbol_addrs` format) |
| `config/images.toml` | the module's sections, for tools that make constants from the map |
| `docs/notes/` | how the game works, per subsystem |
| `docs/re-frontier.md` | the ordered RE evidence chain |
| `docs/prior-art.md` | the exact build, and other work on it |
| `tools/graph.py` | a graph of the menus as JSON, or a node with what flows into it |
| `tools/progress.py` | counts the Progress section |

Licence: MIT. Built with AI assistance (Claude and other LLMs). Not affiliated with Nintendo or Ubisoft.
