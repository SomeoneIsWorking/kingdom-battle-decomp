# Prior art

Target: Mario + Rabbids Kingdom Battle (`010067300059A000`), update 1.9.589692. `main` has build id `3b39e0c06b8841f1baf0ea4d54286bfe`; its unpacked
image has SHA-256 `c5fc52d4549acdb44a96c8bbe953222749c9841356f9a6d479392a39a45c3089`. Searched 2026-12-24.

| project | URL | kind | licence | build match | what may be taken |
|---|---|---|---|---|---|
| nxnative | https://github.com/seedds/nxnative | a runtime that relinks Switch programs for Apple machines, with a profile of this game | MIT | same build ids of `main`, `subsdk0` and `sdk`; its present function is `swapchain_present` here | notes on the page allocator, the shader records in the archive and a draw that blends by a colour its shader does not write; not checked here yet |
| Galanthus | https://github.com/CosmicDreamsOfCode/Galanthus | a library for the Snowdrop engine's files | GPL-3.0 | file formats, not this program | not read; evidence only |
| sparks-of-hope-decomp | https://github.com/SomeoneIsWorking/sparks-of-hope-decomp | symbol map and notes of the next game on the same engine | MIT | another program | names and notes where the engine is the same |

No decompilation or symbol map of the game was found. Copies of nxnative hold the same profile.
