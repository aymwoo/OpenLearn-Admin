## 2025-07-07 - Optimize get_system_info performance
**Learning:** In the Rust backend, calling `sys.refresh_all()` is a significant performance bottleneck because it refreshes all system processes. Additionally, repeatedly instantiating `Disks::new_with_refreshed_list()` is expensive. Also `System::new()` silently fails to refresh CPU stats, requiring `System::new_all()`.
**Action:** Selectively refresh only the required metrics (e.g., `sys.refresh_cpu_usage()` and `sys.refresh_memory()`) and cache `Disks` in `AppState` using a `Mutex`. Update it efficiently with `disks.refresh(true)`.
