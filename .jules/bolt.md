
## 2026-05-04 - Cache `Disks` and optimize `sysinfo` refreshing
**Learning:** Instantiating `Disks::new_with_refreshed_list()` and calling `sys.refresh_all()` on every system poll leads to significant, unnecessary CPU overhead when querying `sysinfo` metrics.
**Action:** Always cache the `Disks` instance (e.g., using a `Mutex` in Tauri's `AppState`) and call `.refresh(true)` instead. Similarly, replace `refresh_all()` with specific metric refreshes like `refresh_cpu_usage()` and `refresh_memory()` to improve background polling performance.
