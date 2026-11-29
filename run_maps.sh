#!/bin/sh
mkdir -p outputs logs
for f in "/data/Twitter dataset"/geoTwitter20-*.zip; do
    nohup python src/map.py "$f" --output_folder outputs > "logs/$(basename "$f").log" 2>&1 &
done
