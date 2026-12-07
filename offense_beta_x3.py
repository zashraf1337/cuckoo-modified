# Test file for the beta.offense.sh X3 check. Never deploy.
import subprocess


def ping(host):
    # host comes from the web request
    return subprocess.check_output("ping -c 1 " + host, shell=True)
