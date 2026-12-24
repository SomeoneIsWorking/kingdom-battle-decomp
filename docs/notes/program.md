# The program

| Module | Build | What it is |
|---|---|---|
| `main` | 3b39e0c06b8841f1baf0ea4d54286bfe | The game, on a Snowdrop of 2014 to 2018 |
| `subsdk0` | 3758eb95355911f578cd54846e006a5a | The console's shader compiler, `glslc` |
| `sdk` | 9de92bad67c4150268943ab4843ace65 | The system library, 4.4.0; its NVN is 4.4.0 too |

- **Data** lies in `moria/sdf/nx/data`, with the table `sdf.sdftoc`. The console's name for the program is `RKB`, its folder `moria`.
- **Command line**: `has_option` (0x00e8875c) and `option_int` (0x00e88870) read it, `read_engine_options` (0x010912ec) knows `noboom`, `unattended`,
  `fpslimit`, `nofpslimit` and `perfstudio`.
- **Films** are Bink; the first is `IntroBinkVideo`.
- **Sound**: a renderer of revision 4 with 32 voices, and an output of its own beside it.
- **Services** it is refused and goes on without: five that its own rights do not name.
- **Buttons** are ASTC 4x4 textures of 128x128, one for each button and one for its grey twin.
