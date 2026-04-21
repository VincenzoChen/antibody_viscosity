for i in {1..600}
do
    # 200mM replica_2
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_NaCl_200_2
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/NaCl/200mM/replica_2
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 150mM replica_1
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_150_1
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/150mM/replica_1
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 150mM replica_2
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_150_2
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/150mM/replica_2
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 150mM replica_3
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_150_3
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/150mM/replica_3
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 150mM replica_4
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_150_4
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/150mM/replica_4
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 150mM replica_5
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_150_5
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/150mM/replica_5
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 250mM replica_1
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_250_1
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/250mM/replica_1
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 250mM replica_2
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_250_2
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/250mM/replica_2
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 250mM replica_3
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_250_3
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/250mM/replica_3
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 250mM replica_4
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_250_4
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/250mM/replica_4
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    # 250mM replica_5
    squeue --format="%.18i %.9P %.30j %.8u %.8T %.10M %.9l %.6D %R"|grep Fab2_ArgCl_250_5
    if [ $? == 1 ]
    then
        cd /home/swsduhpc_group/swsduhpc/data/zchen/antibody/martini/ArgCl/250mM/replica_5
        current_time=`grep until run_md_gpu.sh|awk '{print $6}'`
        if [ $current_time -lt 5000000 ]
        then
            new_time=$(($current_time + 500000))
            sed -i "/until/s/$current_time/$new_time/g" run_md_gpu.sh
            sbatch run_md_gpu.sh
        fi
    fi

    sleep 600
done
