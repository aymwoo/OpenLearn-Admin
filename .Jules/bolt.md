
## 2024-05-30 - System Monitor Over-refreshing
**Learning:** The `sysinfo` crate was doing a full `refresh_all()` and allocating a new `Disks` instance on every single poll from the frontend. This was very inefficient when only CPU, Memory, and Disk capacity are actually used by the frontend dashboard. In `sysinfo` v0.36+, `refresh_all()` is heavy. Disks should be cached and refreshed selectively via `.refresh(true)`.
**Action:** When working with the `sysinfo` crate, cache instances in the application state and only selectively refresh the parts you actually need (e.g., `refresh_cpu_usage`, `refresh_memory`) instead of `refresh_all()`.
