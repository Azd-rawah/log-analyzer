lines = ["Dec 6 02:36:%02d sshd: Failed password for admin from 203.0.113.5" % i for i in range(8)]
lines += ["Dec 6 02:36:50 sshd: Failed password for sara from 198.51.100.7",
          "Dec 6 02:37:10 sshd: Accepted password for sara from 198.51.100.7"]
open("auth.log", "w").write("\n".join(lines) + "\n")