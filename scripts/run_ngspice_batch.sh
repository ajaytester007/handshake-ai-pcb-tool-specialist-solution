#!/usr/bin/env bash
set -e

mkdir -p results

for circuit in circuits/*.cir; do
  name=$(basename "$circuit" .cir)
  echo "Running $name"
  ngspice -b "$circuit" -o "results/${name}.log" || {
    echo "Ngspice failed for $circuit"
    exit 1
  }
done

echo "All simulations completed. Logs are available under results/"
