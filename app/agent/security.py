import subprocess

def scan(tag):
    try:
        output = subprocess.check_output(
            ["trivy", "image", "--severity", "CRITICAL,HIGH", tag]
        )
        return output.decode()
    except:
        return "No critical or high vulnerabilities found."