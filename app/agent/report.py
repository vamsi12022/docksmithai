def create(build_time, size, scan):
    return f"""
========== DockSmith AI Report ==========
Build Time : {build_time} sec
Image Size : {size}

Security Scan:
{scan[:400]}
========================================
"""