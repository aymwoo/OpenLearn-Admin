## 2024-06-25 - Avoid sys.refresh_all() in sysinfo v0.36.1 for performance
**Learning:** Calling `sys.refresh_all()` is extremely slow for periodic system polling. Also, `Disks::new_with_refreshed_list()` adds unnecessary overhead.
**Action:** Instead of `sys.refresh_all()`, selectively update required components (e.g., `sys.refresh_cpu_usage()`, `sys.refresh_memory()`). For disk metrics, cache `Disks` in application state and use `disks.refresh(true)` instead of recreating the structure on every poll.
