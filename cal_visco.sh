for j in {1..5}
do
	cd replica_${j}
	b=0.0
	for i in {1..25}
	do   
		a=`tail -n 1 SELFvisco_${i}.xvg|awk '{print $7}'`
		b=$(echo "scale=4;$b + $a" | bc)
	done
	c=$(echo "scale=4;$b / 25.0" | bc)
	echo $c
	cd ..
done
