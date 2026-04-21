import os
import argparse
import MDAnalysis as mda
import numpy as np
from itertools import combinations
from MDAnalysis.analysis import contacts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="calculate contacts between protein")
    parser.add_argument("-f", "--topology", help="path to the topology")
    parser.add_argument("-t", "--trajectory", help="path to the trajectory")
    parser.add_argument("-p", "--protein_type", help="protein type for calculation")

    args = parser.parse_args()
    topology = args.topology
    trajectory = args.trajectory
    protein_type = args.protein_type

    dir_name = os.path.dirname(topology)
    if protein_type == "fab2":
        out_file = f"{dir_name}/fab2_contact_number.txt"
    else:
        out_file = f"{dir_name}/CRD_contact_number.txt"

    u = mda.Universe(topology, trajectory)

    total_contact = 0

    protein_id = np.arange(1, 33)
    for group in combinations(protein_id, 2):
        for ts in u.trajectory:
            atom_index_one = f"{(group[0]-1)*2100}:{group[0]*2100-1}"
            atom_index_two = f"{(group[1]-1)*2100}:{group[1]*2100-1}"
            if protein_type == "fab2":
                protein = u.select_atoms(
                    f"(index {atom_index_two}) and around 7.5 (index {atom_index_one})",
                    updating=True,
                )
                if len(protein) > 0:
                    total_contact = total_contact + 1
                    print(total_contact, file=open(out_file, "a"))
            else:
                protein = u.select_atoms(
                    f"(index {atom_index_two}) and around 7.5 (((resid 259:269) or (resid 304:307) or (resid 328:335) or (resid 710:720) or (resid 755:758) or (resid 779:786)) and (index {atom_index_one}))",
                    updating=True,
                )
                if len(protein) > 0:
                    total_contact = total_contact + 1
                    print(total_contact, file=open(out_file, "a"))
