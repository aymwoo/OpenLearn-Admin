## 2024-12-07 - Optimize sysinfo polling in Tauri AppState
**Learning:** `sysinfo::System::refresh_all()` is extremely expensive because it evaluates all system metrics (processes, network, etc.), and `Disks::new_with_refreshed_list()` does expensive disk enumeration on every call.
**Action:** When periodically polling system stats, prefer caching `Disks` and calling `disks.refresh(true)`. For `System`, selectively call `sys.refresh_cpu_usage()` and `sys.refresh_memory()` instead of `refresh_all()`.
