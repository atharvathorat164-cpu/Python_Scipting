#!/bin/bash

a=$1
for ((i=1; i<=$a;i++))
do
if ((i%2==0 && i%3==0))
then
echo "CatDog"
elif ((i%3==0 && i%2!=0))
then 
echo "Dog"
elif ((i%2==0 && i%3!=0))
then
echo "Cat"
else
echo "Null"

fi
done
echo "Program Finished"
