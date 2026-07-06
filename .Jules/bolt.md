## 2025-01-20 - Caching Disks and selective sysinfo refresh
**Learning:** The frontend polls `get_system_info` every 2 seconds. Re-creating `Disks::new_with_refreshed_list()` and calling `sys.refresh_all()` on every request is an expensive system call that degrades performance.
**Action:** Cache the `Disks` instance in `AppState` and use selective updates (`disks.refresh(true)`, `sys.refresh_cpu_usage()`, `sys.refresh_memory()`) instead of recreating and fully refreshing every time.
