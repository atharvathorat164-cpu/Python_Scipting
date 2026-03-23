#!/bin/bash
a=$1
b=$2

sub() {
    return $(($b - $a))
}
sub $a $b
echo $?