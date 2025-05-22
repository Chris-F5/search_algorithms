#!/bin/bash
for search in bfs astar; do
    python3 animate.py -s "$search"
done
