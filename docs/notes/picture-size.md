# Picture size

- `display_create` (0x01098344) makes a swapchain of 1920x1080 with two pictures. `swapchain_add_small_size` (0x011086b8) gives it 1280x720 as a second
  size for the console in the hand, `swapchain_use_small_size` (0x01108660) chooses.
- `graphics_for_dock` (0x00760c38) draws the scenes at 5/6 of that, and so does `graphics_for_hand` (0x00760ae8), through `scene_scale_set` (0x00abf250). The
  command line's `720p` makes everything 1280x720 and the part 1.
- **Memory** for graphics comes from `graphics_heap_table`, as in Sparks of Hope: 768 MB of textures, 300 MB of render targets.
