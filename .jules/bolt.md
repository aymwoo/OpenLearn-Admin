## 2024-05-19 - Avoid sysinfo refresh_all and cache Disks
**Learning:** `sys.refresh_all()` is expensive as it refreshes process lists and other unneeded components when only CPU/Memory are needed. `Disks::new_with_refreshed_list()` blocks to read all disk details on every call.
**Action:** Only refresh needed components (e.g. `sys.refresh_cpu()`, `sys.refresh_memory()`). Cache `Disks` in `AppState` and use `.refresh(true)` instead of instantiating a new one on every call to `get_system_info`.
