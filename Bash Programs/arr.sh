#!/bin/bash

arr=(10 7 9 5 2 11 6 15 8 4)

arr2=$(echo ${arr[@]} | tr ' ' '\n' | sort -n)

echo "$arr2"