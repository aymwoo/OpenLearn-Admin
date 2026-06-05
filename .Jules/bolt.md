
## 2026-06-05 - Optimize `get_system_info` polling in Rust backend
**Learning:** In the Tauri backend using the `sysinfo` crate (v0.36.1), frequently polling system metrics using `sys.refresh_all()` is a significant CPU bottleneck. Calling `Disks::new_with_refreshed_list()` on every API call is also highly inefficient.
**Action:** Selectively refresh metrics instead. We updated `get_system_info` to only call `sys.refresh_cpu_usage()` and `sys.refresh_memory()`. For disks, we cached the `Disks` instance in `AppState` using a `Mutex` and now refresh it using `disks.refresh(true)` on each call. This significantly reduces CPU overhead during periodic system status updates.
