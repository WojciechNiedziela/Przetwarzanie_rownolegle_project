#!/bin/bash

THREADS=(1 2 4 8 16)
N=16

for t in "${THREADS[@]}"
do
    echo "Threads: $t"

    export OMP_NUM_THREADS=$t

    ./geng $N 2>/dev/null | ./sito5

    mv wyniki.csv data_${t}.csv

done