## 2024-06-29 - Optimize Disk and CPU Polling in Backend
**Learning:** The `sysinfo` crate can be expensive when polling for system metrics. Calling `sys.refresh_all()` unnecessarily refreshes static data, and re-instantiating `Disks::new_with_refreshed_list()` continuously causes high I/O wait and CPU spikes.
**Action:** Always selectively refresh only the needed metrics (e.g., `sys.refresh_cpu_usage()`, `sys.refresh_memory()`) and cache/reuse instances like `Disks` (by calling `disks.refresh(true)`) when performing periodic polling in Rust backends.
