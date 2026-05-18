## 2024-05-18 - Optimize system info polling in Tauri backend
**Learning:** `sysinfo::System::refresh_all()` is extremely expensive as it reads processes, networks, and components. Similarly, creating `Disks::new_with_refreshed_list()` parses mount points from scratch.
**Action:** When periodically polling system metrics, avoid `refresh_all()`. Use selective refresh methods like `refresh_cpu_usage()` and `refresh_memory()`. Cache the `Disks` object in `AppState` and update it efficiently via `disks.refresh(true)`.
