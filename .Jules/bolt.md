## 2026-06-25 - Optimize backend system info polling
**Learning:** Polling system metrics every 2 seconds on the backend via `sys.refresh_all()` and allocating new `Disks::new_with_refreshed_list()` unnecessarily consumes CPU and increases latency, as the sysinfo crate does expensive operations to fetch all stats.
**Action:** Always cache instances like `System` and `Disks` in `AppState` and use selective refreshes (`sys.refresh_cpu_usage()`, `sys.refresh_memory()`, `disks.refresh(true)`) to minimize overhead in frequent API calls.
