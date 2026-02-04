import os
import platform
import getpass


def collect():
    return [
        f"User: {getpass.getuser()}",
        f"UID: {os.getuid()}",
        f"Groups: {os.getgroups()}",
        f"OS: {platform.platform()}",
        f"Kernel: {platform.release()}",
    ]
