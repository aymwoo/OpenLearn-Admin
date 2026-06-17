## 2024-06-17 - Optimize sysinfo polling
**Learning:** Polling system info via Tauri backend using `sys.refresh_all()` and `Disks::new_with_refreshed_list()` on an interval is unnecessarily expensive and blocks.
**Action:** Always selectively refresh only required data points (e.g. `sys.refresh_cpu_usage()`, `sys.refresh_memory()`), and cache heavy structs like `Disks` in `AppState`, updating them with `disks.refresh(true)` instead of recreating them.
