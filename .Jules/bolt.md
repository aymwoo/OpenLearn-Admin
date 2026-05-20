## 2024-05-20 - Cache Disks and selectively refresh system info
**Learning:** Calling `sys.refresh_all()` and `Disks::new_with_refreshed_list()` periodically causes a massive performance overhead in Tauri backends.
**Action:** Use specific refresh methods like `refresh_cpu_usage` and `refresh_memory`, and cache the `Disks` instance in `AppState`, updating it with `disks.refresh(true)`.
