# generate martini parameter for Fab2
martinize2 -f Fab2_mini.pdb -x Fab2_CG.pdb -o Fab2_CG.top -scfix -cys auto -merge A,B,L,H

# apply OLIVE model
python /home/chenzhao/data/huang_lab/softwares/OLIVES/OLIVES_v2.0.1_M3.0.0.py -c Fab2_CG.pdb -i molecule_0.itp

# modify the atom type
python /data/chenzhao/huang_lab/others/for_others/antibody/replace_atom_name.py -f molecule_0.itp -o new_molecule_0.itp

# insert 32 Fab2 into box
gmx insert-molecules -ci Fab2_CG.pdb -o Fab_CG_box.pdb -box 32.10070 32.10070 32.10070 -nmol 32

# add solvent and ions
python2.7 /home/chenzhao/data/huang_lab/script/martini/insane.py -f Fab2_CG_box.pdb -o system.gro -p Fab2_CG.top -box 32.1007,32.1007,32.1007 -sol W:100 -salt 0.15
