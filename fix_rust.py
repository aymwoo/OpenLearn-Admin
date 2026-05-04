with open("src-tauri/src/lib.rs", "r") as f:
    content = f.read()

content = content.replace("disks.refresh(true);", "disks.refresh(true); // sysinfo 0.36.1 compatibility")

with open("src-tauri/src/lib.rs", "w") as f:
    f.write(content)
