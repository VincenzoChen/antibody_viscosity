import argparse

replace_rule = {
    "GLN": {"P2": "QR0", "P5": "QR1"},
    "CYS": {"P2": "CR0", "TC6": "CR1"},
    "LEU": {"P2": "LR0", "SC2": "LR1"},
    "ILE": {"P2": "IR0", "SC2": "IR1"},
    "MET": {"P2": "MR0", "C6": "MR1"},
    "ASN": {"P2": "NR0", "SP5": "NR1"},
    "ASP": {"P2": "DR0", "SQ5n": "DR1"},
    "GLU": {"P2": "ER0", "Q5n": "ER1"},
    "THR": {"P2": "TR0", "SP1": "TR1"},
    "SER": {"P2": "SR0", "TP1": "SR1"},
    "LYS": {"P2": "KR0", "SC3": "KR1", "SQ4p": "KR2"},
    "ARG": {"P2": "RR0", "SC3": "RR1", "SQ3p": "RR2"},
    "HIS": {"P2": "HR0", "TC4": "HR1", "TN6d": "HR2", "TN5a": "HR3"},
    "PHE": {"P2": "FR0", "SC4": "FR1", "TC5": "FR2"},
    "TYR": {"P2": "YR0", "TC4": "YR1", "TC5": "YR2", "TN6": "YR3"},
    "TRP": {"P2": "WR0", "TC4": "WR1", "TN6d": "WR2", "TC5": "WR3"},
    "ALA": {"SP2": "AR0", "TC3": "AR1"},
    "GLY": {"SP1": "GR0"},
    "PRO": {"SP2a": "PR0", "SC3": "PR1"},
    "VAL": {"SP2": "VR0", "SC3": "VR1"},
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="replace atom name in martini itp")
    parser.add_argument("-f", "--in_file", help="Path to martini itp file")
    parser.add_argument(
        "-o", "--out_file", help="Path to output the modified martini itp file"
    )

    args = parser.parse_args()
    in_file = args.in_file
    out_file = args.out_file

    f1 = open(out_file, "w")

    with open(in_file, "r") as f:
        flag = False
        for line in f.readlines():
            print(line)
            if line == "\n":
                flag = False
            if not flag:
                f1.write(line)
            else:
                if line.split()[1] == "Q5":
                    f1.write(line)
                else:
                    residue_name = line.split()[3]
                    old_atom = line.split()[1]
                    new_atom = replace_rule[residue_name][old_atom]
                    new_line = f"{line.split()[0]} {new_atom} {line[10:]}"
                    f1.write(new_line)
            if line == "[ atoms ]\n":
                flag = True

    f1.close()
