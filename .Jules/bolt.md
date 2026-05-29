## 2024-05-19 - Optimize get_system_info polling
**Learning:** Polling system info via `sysinfo` with `System::refresh_all()` iterates over all running processes, network interfaces, and more, which is a costly operation (can take tens/hundreds of ms). Additionally, instantiating `Disks::new_with_refreshed_list()` directly every time requires slow OS-level disk discovery.
**Action:** Always selectively refresh only the needed metrics (e.g. `refresh_cpu_usage`, `refresh_memory`), and cache expensive initializations like `Disks` in `AppState` while using `refresh(true)` instead.
