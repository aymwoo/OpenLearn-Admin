## 2024-07-04 - Optimize system info polling performance
**Learning:** Calling `sys.refresh_all()` and `Disks::new_with_refreshed_list()` on every poll is expensive and unnecessarily refreshes processes, networks, and recreates disk lists, leading to high CPU usage.
**Action:** Selectively refresh metrics using `sys.refresh_cpu_usage()` and `sys.refresh_memory()`. Cache `Disks` in application state, initialize it with `Disks::new_with_refreshed_list()`, and refresh the existing list via `disks.refresh(true)`.
