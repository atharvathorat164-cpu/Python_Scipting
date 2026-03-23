#!/bin/bash
a=$1
b=$2
add() {
    return $(($1 + $2))
}

add $a $b
echo $?