# الاسم: محمد رعد عبد الامير

import socket
import requests
import uuid
import subprocess

class SystemInfo:
    def get_local_ip(self):
        try:
            return socket.gethostbyname(socket.gethostname())
        except:
            return "خطأ"

    def get_public_ip(self):
        try:
            return requests.get("https://api.ipify.org").text
        except:
            return "خطأ"

    def get_mac_address(self):
        try:
            mac = uuid.getnode()
            mac = ':'.join(("%012X" % mac)[i:i+2] for i in range(0, 12, 2))
            return mac
        except:
            return "خطأ"

    def get_wifi_password(self):
        try:
            data = subprocess.check_output("netsh wlan show profiles", shell=True, text=True)
            names = [line.split(":")[1].strip() for line in data.split("\n") if "All User Profile" in line]
            res = {}
            for n in names:
                d = subprocess.check_output(f'netsh wlan show profile "{n}" key=clear', shell=True, text=True)
                for l in d.split("\n"):
                    if "Key Content" in l:
                        res[n] = l.split(":")[1].strip()
                        break
                else:
                    res[n] = "ماكو"
            return res
        except:
            return "خطأ"

x = SystemInfo()
print("Local IP:", x.get_local_ip())
print("Public IP:", x.get_public_ip())
print("MAC:", x.get_mac_address())
print("Wi-Fi Passwords:")
r = x.get_wifi_password()
if isinstance(r, dict):
    for n, p in r.items():
        print(n, ":", p)
else:
    print(r)
