# Kingdom Battle RE frontier

## KB-00: Identify the build
- status: grounded
- evidence: build id in the header of `main` (docs/prior-art.md).

## KB-01: Function boundaries
- status: partial
- evidence: 130,671 entries in `main`'s own unwind table (`tools/progress.py`).

## KB-02: What limits the frame rate
- status: grounded
- deps: KB-00
- evidence: docs/notes/frame-rate.md; in the running game 60 in `g_fps_option_most` gives 60 pictures a second and 30 gives 30.

## KB-03: The clock follows real time
- status: partial
- deps: KB-00
- evidence: `timer_begin_frame`; in the running game, game time over real time is 0.9995 to 1.0000 at both rates.
- gap: what the constants of 1/30 s are for.

## KB-04: The size of the pictures
- status: grounded
- deps: KB-00
- evidence: docs/notes/picture-size.md; the running game draws 1280x720 to 3840x2160 when these places are changed.

## KB-05: The graphs of the menus
- status: partial
- deps: KB-00
- evidence: docs/notes/graphs.md; `tools/graph.py` reads the five graphs of the pause menu to their last byte.
- gap: the other methods of a node, and most fields of the runner.
