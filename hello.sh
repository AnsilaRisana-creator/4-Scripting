#!/bin/bash

if [ -z "$1" ]; then
  echo "Usage: ./hello.sh <name>"
  exit 1
fi

name=$1
current_time=$(date)

echo "Hello $name, right now the time is $current_time"
