## 2024-06-25 - Cache sysinfo Disks in AppState
**Learning:** Polling disk stats repeatedly with `sysinfo::Disks::new_with_refreshed_list()` causes unnecessary overhead by fully recreating the list and parsing all disks metadata from the OS repeatedly on every poll (e.g., every 2s for a dashboard).
**Action:** When repeatedly polling disk stats in a Tauri backend, cache the `Disks` struct (e.g., inside `AppState`) and call `disks.refresh(true)` instead.
