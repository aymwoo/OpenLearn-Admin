## 2024-05-24 - Sysinfo Polling Performance
**Learning:** `sys.refresh_all()` is expensive for periodic polling in the Rust backend as it scans processes, networks, and components unnecessarily. `Disks::new_with_refreshed_list()` is also expensive to instantiate on every call.
**Action:** Selectively call `sys.refresh_cpu_usage()` and `sys.refresh_memory()`. Cache `Disks` in a `Mutex` within `AppState` and refresh it using `disks.refresh(true)` instead.
