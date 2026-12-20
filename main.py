import re, sys

# Sum every took=<value>ms timing in the log.
t = sum(map(float, re.findall(r"took=\s*([\d.]+)\s*ms", sys.stdin.read())))
print(int(t) if t == int(t) else t)
