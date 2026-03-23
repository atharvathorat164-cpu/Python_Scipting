#!bin/bash
a=$1

Even() {
    for ((i=1; i<=$a; i++))
    do
    if ((i%2 == 0))
    then
    echo $i
    fi
    done
}
Even $a