
## 2026-06-28 - Optimize sysinfo polling
**Learning:** When using the `sysinfo` crate for periodic polling, `sys.refresh_all()` is overly expensive because it polls all processes, network stats, and other unnecessary data. In addition, creating a new `Disks::new_with_refreshed_list()` on every poll is computationally intensive.
**Action:** Selectively refresh only required metrics (e.g., `sys.refresh_cpu_usage()`, `sys.refresh_memory()`) and cache the `Disks` object in `AppState`, explicitly updating it using `disks.refresh(true)`.
