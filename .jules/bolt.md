
## 2024-05-18 - Optimize system info polling performance
**Learning:** In Tauri applications using the `sysinfo` crate for periodic polling, calling `System::refresh_all()` is a performance bottleneck because it unnecessarily refreshes all processes and metrics. Also, repeatedly recreating `Disks::new_with_refreshed_list()` is expensive.
**Action:** Selectively refresh only the required metrics (e.g., `sys.refresh_cpu_usage()` and `sys.refresh_memory()`). For disk information, cache the `Disks` instance in `AppState` and use `disks.refresh(true)` to update it in place.
