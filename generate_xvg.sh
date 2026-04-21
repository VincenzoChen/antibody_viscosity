for i in {1..5}
do
  cd replica_${i}
  for j in {1..25}
  do
    begin_time=$((($j-1)*200000))
    end_time=$(($j*200000))
    echo -e 'Temperature\nPressure\nPres-XX\nPres-XY\nPres-XZ\nPres-YX\nPres-YY\nPres-YZ\nPres-ZX\nPres-ZY\nPres-ZZ\n\n'|/home/swsduhpc_group/swsduhpc/data/zchen/gromacs-2025.4/build/bin/gmx energy -f prod.edr -o energy_${j}.xvg -b ${begin_time} -e ${end_time}
  done
  cd ..
done
