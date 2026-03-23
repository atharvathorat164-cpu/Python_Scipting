#!/bin/bash
large() {
    if (($1 > $2 && $2 > $3))
    then
    echo "$2 is biggest"
    elif (($1 > $3 && $1 > $2))
    then
    echo "$1 is bigger"
    else
    echo "$3 is beggest"
    fi
}
large $1 $2 $3