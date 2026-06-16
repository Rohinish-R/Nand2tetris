inp = " Not(in = in[*], out = out[*]); "
out = ""

for idx in range(16):
    out += inp.replace("*", str(idx))
    out += "\n"

print(out)
