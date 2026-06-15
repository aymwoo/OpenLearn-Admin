## 2024-06-15 - Optimize backend system info polling
**Learning:** The sysinfo crate v0.36.1 API method Disks::refresh() requires a boolean parameter `remove_not_listed_disks` (i.e. `refresh(true)`) which contradicts earlier versions. In addition, Disks::new_with_refreshed_list() has very high overhead when called repeatedly.
**Action:** When working with sysinfo v0.36.1 in Rust, always verify the arguments required by the version's API, and strictly cache the `Disks` struct and update it using `disks.refresh(true)` to improve performance.
