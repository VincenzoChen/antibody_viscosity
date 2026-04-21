for j in {1..5}
do 
	cd replica_${j}
	for i in {1..25}
       	do   
		../../../../gmx_gk_autocorr/main.o energy_${i}.xvg start.gro
	     	mv SELFautocorr.xvg SELFautocorr_${i}.xvg
	     	mv SELFvisco.xvg SELFvisco_${i}.xvg
       	done
       	cd ..
done
