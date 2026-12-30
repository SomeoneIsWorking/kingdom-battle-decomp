# Graphs of the menus

Menus are graphs of small nodes, `moria/ui/graphs/*.muigraph`. `tools/graph.py` reads them.

## The file

`ff 'BVM'`, a count and that many strings, each with its length, then one value.

- **Numbers** have a variable length: the top two bits of the first byte say how many bytes follow (0, 1, 3, 7), its other six bits are the
  lowest. With bytes following the whole is signed, except for how many of something there are.
- **A value** starts with a tag:

| Tag | Value | Tag | Value |
|---|---|---|---|
| 0 | nothing | 8 | four numbers |
| 1 | a table: how many in its list, how many pairs, then both | 9 | three floats |
| 2, 3 | true, false | 0xB | two floats |
| 4 | a number | 0xC | a pin: node, pin |
| 5 | eight bytes | 0xD, 0xE | a string, a file name, by place in the list |
| 6 | a float | 0xF | sixteen bytes |
| 7 | four floats | 0x10 | an identity |

- **In it**: `runner.nodes`, `runner.data` (wires from a source to its ends), `runner.exec.execInfo` (for each node where its pins start and how many
  they are) and `variables`.

## In memory

- `graph_load` (0x00eeb438) makes the nodes. At `graph_nodes_made` they are there, in the file's order and not wired yet; x19 is the graph,
  its runner at +0x78.
- The runner has at +0x30 a list of eight bytes for each node, whose first four say where its record is, and their count as 16 bits
  at -4. The records are at +0x58. Each starts with the node's object, then the count of its pins at +0xA and their numbers from +0xC.
- Then a node whose type has a byte other than 0 at +0x154 is given up for one object that all of its type share, at `graph_node_shared`; the others
  get a call of the method at 0x80. The nodes before the first that runs (constants and variables) are taken out of the list, so later numbers are lower.
- At `graph_run_node` the engine calls the method at 0x78 of the node's table with the node and its pins: their addresses from +0x20, the number of
  the node at +0x820, how many pins at +0x822, whether it failed at +0x824. Outputs come before inputs.
- A type of node has 80 to 88 methods; the one at 0x80 calls others of the table, up to 0x278.
- A value is 0x20 bytes. Bit 0 of its last byte says that the content is elsewhere, at the address it starts with.
- `MultiSelect` and `MultiSelectExecute` take the first input for a number out of range.
- The last eight bytes of a value say what it is: 0x0205000100000000 is a string, whose up to 15 letters are the value's first bytes; a line of the translations has
  0x0b13000100000000. `GraphicsText` draws either.
- `string_assign` (0x00f3d0b8) sets a string from letters that end in 0.

## The Options page of the pause menu

`pause_menu_manager` (877 nodes; 957 in `dlc/dlc03/dlc03_pause_menu_manager`) keeps the selection and acts on a press, `pause_menu_generic` (2690; 2817 in
`pause_menu_generic_new`) draws the page. The page has two rows, Camera X-Axis and Vibration Feature, and Credits once the story is over.

| What | Manager | DLC's manager |
|---|---|---|
| How many rows | 308 | 305 |
| Whether the selected row has a choice (row below 2) | 222 | 257 |
| The line that explains the row | 429 | 495 |
| Which row a press to a side acts on | 676 | 755 |
| Whether there was a press to a side (input 1 right, 2 left) | 677 | 756 |
| The turned over value of Camera X-Axis | 680 | 759 |

| What | Page | New page |
|---|---|---|
| Its inputs: 2 rows, 3 the selected one, 18 whether it is Options | 1748 | 1806 |
| How many rows to draw | 1753 | 1811 |
| The number in the loop, for the selection, the name, the height, the value, the arrows, the shift of Credits | 1960 to 1965 | 2066 to 2071 |
| Whether the row is Credits, for its value and its shift | 1977, 1982 | 2083, 2088 |
| Whether the row has arrows | 1979 | 2085 |
| Its name, its value | 1983, 2006 | 2089, 2107 |

## The other pages of the pause menu

The manager's variable `SubMenuIndex` is 1 on the first page, 2 in what a row opens and 3 once that is confirmed; `SubMenuSelection[1]` is the chosen row, from 1.
Quit to Main Menu is the last row in every state of the game.

| What | Manager | DLC's manager |
|---|---|---|
| How many rows, one node for each state of the game | 293, 302, 323, 326, 327 | 295, 299, 300 |
| The count is kept (`EntriesNumber`), only while the first page shows | 345, 495, 508, 531, 598 | 349, 558, 607 |
| Which row is Options, taken to be `EntriesNumber` less 1; its page takes presses only when that row was chosen | 783 | 863 |
| Which row was chosen | `MultiSelectExecute` 347, 482, 497, 498, 509, 534, 588, 589, 600, 601 | its name, looked up at 282, 283, 290 less 1 |
| The question before quitting | 464 to 470, by the state of the game | 531 |
| Whether that is confirmed, which runs `QuitAndSave` | 475 | 537 |

The page's inputs are named in its file. Of the ones above, 16 says that it is a question, 22 that it is the menu after a lost battle. The name of a row
of these pages is node 1968 (2074 in the new page).

## The title's rows

`mainmenu/startpage.muigraph` (1339 nodes). The rows are lists of `MainMenuEntryID`, one for each of the game's modes and with or without the add-on.

| What | Node |
|---|---|
| How many rows | 752 |
| The number in the loop, for the name | 853 |
| Drawing the name, input 23 | 994 |
| Which row was chosen; what that starts, by its identity | 753; 1145 |
| Where the list, the add-on's band and its picture are | 845, 768, 1003 |
| Versus Mode asks first: whether to ask, its text, confirmed | 1156, 1169, 1166 |
| Whether 3 s have passed, before which that question takes no answer | 728 |

`StepCounter` says what the title does (node 1023 runs it): 0 waits for the press to start, 1 shows the cards about unlocked add-ons, 2 is the menu, 5 the news after
the story's end, 6 chooses between those two. After the press node 1041 sets it to 1 when `DLCPopup_GetVersionInfoConditionNotYetShown` (720) has an add-on, else to 6. Confirming
a card marks it as shown in the save (1098) and goes to 6 after the last (1104).

The question is `new_dlcs_popup.muigraph` (724 nodes); node 668 draws the word beside its confirm button, input 23.

## The opening

`boot/boot.muigraph` (242 nodes) shows what comes before the title, one page at a time. Its number is the variable Page Index, which node 107
(`MultiSelectExecute`, input 1) reads; every page goes on by adding 1 to it.

| Page | Shows | Goes on when |
|---|---|---|
| 0 | nothing | its input Is started is set, once the game has loaded enough |
| 1 | the epilepsy warning, if its input asks for it: 10 s of the graph's timeline | the timeline stops (node 123) |
| 2 | the Ubisoft film, `video_ubi_logo_1080p.bk2` | the film ends (the last input of node 135) |
| 3 | the Snowdrop logo: 3.5 s of the timeline | the timeline stops (node 142) |
| 4 | the game's own picture, then a wheel while the profile loads, then the languages if none was chosen | the output completed is set |

Only pages 0 and 4 wait for something the game needs. Page 1 also gives the output Load Lang From Profile as it ends.
