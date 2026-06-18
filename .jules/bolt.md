## 2024-06-18 - Optimize system info polling performance
**Learning:** Polling system info via `System::refresh_all()` and `Disks::new_with_refreshed_list()` is a major performance bottleneck for frequent checks in Rust/Tauri. The `sysinfo` crate requires specific flags for efficient refresh on Disks.
**Action:** Selectively refresh system metrics with `refresh_cpu_usage()` and `refresh_memory()`. Cache `Disks` struct and use `disks.refresh(true)` instead of recreating the list.
