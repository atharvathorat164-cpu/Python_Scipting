#!/bin/bash
a=$1
for ((i=10; i>=0; i--))
do
echo $a" X "$i" = "$(($i * $a))
done
echo "Reverse table Complected"


Normal_Table() {
    c=$1
    for ((i=1; i<=10; i++))
    do
    echo $c" X "$i" = "$(($i * $c))
    done
    echo "Normal table called"
}
Normal_Table $a