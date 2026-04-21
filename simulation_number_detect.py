import argparse
import numpy as np
from itertools import combinations

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="detect the simulation number")
    parser.add_argument("-f", "--in_file", help="Path to the visco file")
    parser.add_argument("-o", "--out_file", help="Path to output file")

    args = parser.parse_args()
    in_file = args.in_file
    out_file = args.out_file

    visco = []
    with open(in_file, "r") as f:
        for line in f.readlines():
            visco.append(float(line.strip()))

    with open(out_file, "w") as f:
        for group in combinations(visco, 4):
            new_group = np.array(group)
            mean = np.mean(new_group)
            standard_error = np.std(new_group)
            f.write(f"{round(mean,2)},{round(standard_error,2)}\n")
