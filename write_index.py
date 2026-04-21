with open("index.ndx", "w") as f:
    for i in range(0, 32):
        line = ""
        for resid in range(i * 2100 + 1, i * 2100 + 2101):
            line = line + f"{resid} "
        f.write(f"[ fab_{i+1} ]\n")
        f.write(f"{line}\n")
