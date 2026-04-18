def proc(x, y, z):
    r = []
    t = 0
    i = 0
    while i < len(x):
        a = x[i]
        n = a["n"]
        p = a["p"]
        c = a["c"]
        cl = a.get("cl", "normal")
        if c > 0:
            s = p * c
            if y == "VIP":
                s = s - (s * 0.2)
            else:
                if y == "REG":
                    s = s - (s * 0.1)
                else:
                    s = s
            if cl == "fragil":
                s = s + 5
            else:
                if cl == "urgente":
                    s = s + 10
                else:
                    s = s + 0
            if z == "MAD":
                s = s + 3
            else:
                if z == "BCN":
                    s = s + 4
                else:
                    if z == "VAL":
                        s = s + 5
                    else:
                        s = s + 7
            if c >= 10:
                s = s - 3
            else:
                s = s
            r.append(n + ":" + str(round(s, 2)))
            t = t + s
        i = i + 1
    if len(r) == 0:
        return "sin pedidos"
    else:
        return " | ".join(r) + " | TOTAL=" + str(round(t, 2))
