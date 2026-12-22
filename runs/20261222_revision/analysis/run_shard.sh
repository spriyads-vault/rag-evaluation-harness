#!/bin/bash
# run_shard.sh RAW SYSTEM K N TAG
R=$HOME/mnt/rag-evaluation-harness; mkdir -p $HOME/work/shards
cd $HOME/work && OMP_NUM_THREADS=${THREADS:-4} HF_HOME=$HOME/work/hf HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
 timeout 170 ./venv/bin/python nli_shard.py $R "$1" "$2" "$3" "$4" $HOME/work/shards/"$5"_"$3".json 2>&1 | grep -v -i "warning\|loading weights\|allowed_objects\|JsonPlus"
