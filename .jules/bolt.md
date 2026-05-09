## 2024-05-09 - Sysinfo Caching Optimization
**Learning:** Using `sys.refresh_all()` and repeatedly instantiating `Disks::new_with_refreshed_list()` from the `sysinfo` crate are major performance bottlenecks when periodically polling system states in the Tauri backend.
**Action:** Always cache long-lived system monitoring structures like `Disks` in application state, and update them using `.refresh(true)`. Additionally, selectively refresh only the required metrics (e.g., `.refresh_cpu_usage()`, `.refresh_memory()`) instead of refreshing everything globally.
