import subprocess, time

def build_image(tag):
    start = time.time()
    subprocess.run(["docker", "build", "-t", tag, "."], check=True)
    return round(time.time() - start, 2)

def image_size(tag):
    out = subprocess.check_output(["docker", "images", tag, "--format", "{{.Size}}"])
    return out.decode().strip()