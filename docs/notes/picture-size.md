# Picture size

- `display_create` (0x01098344) makes a swapchain of 1920x1080 with two pictures. `swapchain_add_small_size` (0x011086b8) gives it 1280x720 as a second
  size for the console in the hand, `swapchain_use_small_size` (0x01108660) chooses.
- `graphics_for_dock` (0x00760c38) draws the scenes at 5/6 of that, and so does `graphics_for_hand` (0x00760ae8), through `scene_scale_set` (0x00abf250). The
  command line's `720p` makes everything 1280x720 and the part 1.
- **Memory** for graphics comes from `graphics_heap_table`, as in Sparks of Hope: 768 MB of textures, 300 MB of render targets.
- The swapchain keeps its sizes at the offsets Sparks of Hope's display has (+0x20 to +0x284, that decomp's `docs/notes/picture-size.md`);
  `swapchain_add_small_size` takes the address of the size, not the size. The window is made anew at 0x0110827c when +0x278 and +0x279 differ.
- `graphics_mode_ran` (0x00760f88) runs once a picture and asks at its tenth call whether the console is docked.
- The drawing is queued and waited for as in Sparks of Hope (`drawing_queue`, `drawing_wait`), and a picture is shown in the turn after its own:
  `draw_commands_open` to `draw_commands_close`, called in that order at 0x010923ac.
- **The last passes** of a frame are those of Sparks of Hope (that decomp's note, "From the scene to the picture").
