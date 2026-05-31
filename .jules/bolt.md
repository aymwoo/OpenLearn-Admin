
## 2024-05-31 - [Optimize system info polling]
**Learning:** `sysinfo::System::refresh_all()` is expensive as it refreshes networks, processes, etc., which are unnecessary when only CPU and memory are needed. Refreshing `Disks::new_with_refreshed_list()` on every call is also inefficient. Caching `Disks` in `AppState` and using targeted refreshes improves performance.
**Action:** Replace `sys.refresh_all()` with `sys.refresh_cpu_usage()` and `sys.refresh_memory()`. Cache `Disks` in `AppState` and use `disks.refresh()` instead of recreating it.
