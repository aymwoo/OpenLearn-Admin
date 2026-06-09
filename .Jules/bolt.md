
## 2024-05-20 - Optimize system info polling in Tauri backend
**Learning:** Polling system info frequently using `sys.refresh_all()` is a major bottleneck in Tauri/Rust because it re-enumerates and checks everything (processes, disks, networks, users, etc.). Refreshing `Disks` iteratively with `Disks::new_with_refreshed_list()` adds heavy overhead.
**Action:** Selectively refresh only required system metrics (e.g. `sys.refresh_cpu_usage()`, `sys.refresh_memory()`). Cache heavy structs like `Disks` in `AppState` wrapped in a `Mutex`, and call `disks.refresh(true)` instead of instantiating new lists on every poll.
