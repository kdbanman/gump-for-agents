#!/bin/sh
# queue4.sh: the order in which the sets were run once four cores were free (three for the runs, one for counting).
cd "$(dirname "$0")"
./run.sh g12 3; ./run.sh b12 3; ./drop.sh 5 3; ./run.sh c16 3; ./run.sh c16m 3; ./run.sh c12m 3
./run.sh c12L 3 7013 7036; ./run.sh g12L 3 7501 7512; ./run.sh fg12 3 8101 8106; ./run.sh bg12 3; ./drop.sh 8 3 small
