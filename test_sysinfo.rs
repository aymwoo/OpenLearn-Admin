use sysinfo::Disks;

fn main() {
    let mut disks = Disks::new_with_refreshed_list();
    disks.refresh();
}
