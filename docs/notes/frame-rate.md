# Frame rate and clock

As in [Sparks of Hope](https://github.com/SomeoneIsWorking/sparks-of-hope-decomp/blob/main/docs/notes/frame-rate.md), with one more setting.

- `application_run_frame` (0x01091f38) clears the least and most rate each turn. It asks for `g_fps_setting_most` with priority 0, then for the
  two options of the command line, `g_fps_option_least` and `g_fps_option_most`, with priority 1.
- `swapchain_present` (0x011084d4) turns the result into an interval of 1 above 30 pictures a second and of 2 otherwise.
- The game's modes ask for a least rate of 30 and no most.
- `fps_setting_apply` (0x00abf194) is a graphics setting that knows 30, 60 and 120. Nothing seen so far changes it.
- **Clock**: `timer_begin_frame` (0x00f76218) takes the mean of the last seven measured frames as its step. `timer_set_max_rate` (0x00f765c4) and
  `timer_set_min_rate` (0x00f765e8) bound it.
- 1/30 s is a constant in four places: two default steps and two waits on summed time.
