## 2024-05-10 - Sysinfo Performance Optimization
**Learning:** Using `sys.refresh_all()` in the sysinfo crate is a performance bottleneck when polling for system info periodically, as it refreshes many unused system states. In sysinfo v0.36.1, `Disks::new_with_refreshed_list()` is also an expensive call compared to caching `Disks` and calling `.refresh(true)`.
**Action:** Selectively refresh only required metrics (e.g., `sys.refresh_cpu_usage()`, `sys.refresh_memory()`). Cache expensive state objects like `Disks` and refresh them instead of recreating them on every poll.
