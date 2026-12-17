#!/bin/bash
for i in $(seq 60); do node renf.mjs $1 $2 >> ren$1.log 2>&1 && break; sleep 2; done
