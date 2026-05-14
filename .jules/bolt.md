## 2024-05-14 - Optimize system info polling in Tauri backend
**Learning:** The sysinfo crate's `refresh_all()` is extremely expensive. In sysinfo v0.36.1, `Disks::new_with_refreshed_list()` should not be instantiated repeatedly on each poll.
**Action:** Selectively update system metrics (e.g., `sys.refresh_cpu_usage()`, `sys.refresh_memory()`) and cache `Disks` in `AppState` so that we can call `.refresh(true)` instead.
