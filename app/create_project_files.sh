#!/bin/bash

n="$1"
prefix=proyecto

mkdir -p "${prefix}_${n}"
touch "${prefix}_${n}/${prefix}_${n}.txt" "${prefix}_${n}/${prefix}_${n}.py"

echo "${prefix}_${n} created"