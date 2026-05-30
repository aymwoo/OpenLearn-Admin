
## 2024-05-30 - sysinfo refresh_all Performance Bottleneck
**Learning:** Found a major performance bottleneck in `src-tauri/src/lib.rs`'s `get_system_info` command where `sys.refresh_all()` and `Disks::new_with_refreshed_list()` were called on every poll. This forced the system to redundantly query all metrics and recreate disk listings, causing high CPU usage.
**Action:** Selectively refresh required metrics using `sys.refresh_cpu_usage()` and `sys.refresh_memory()`. Cache `Disks` inside `AppState` and update it via `disks.refresh(true)` to avoid expensive recreation, significantly reducing processing overhead.
