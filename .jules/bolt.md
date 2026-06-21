## 2024-06-21 - Optimize system state polling backend
**Learning:** Calling `sys.refresh_all()` is a highly expensive operation when periodically polling system metrics, as it refreshes all components, disks, users, and networks, even if only CPU/memory are required.
**Action:** Use selective refresh methods like `sys.refresh_cpu_usage()` and `sys.refresh_memory()` to improve polling performance and cache disks instead of rebuilding it every time.
