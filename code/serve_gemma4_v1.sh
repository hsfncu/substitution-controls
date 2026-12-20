#!/bin/bash
# Model server (vLLM 0.32.0). Set VLLM and MODELS to your own paths.
V=${VLLM:-vllm}; M=${MODELS:-$HOME/models}
OFF=${1:-6}
VLLM_USE_FLASHINFER_SAMPLER=0 exec $V serve $M/gemma-4-31B-it-FP8-dynamic --served-model-name gemma4 --port 8100 --max-model-len 16384 --gpu-memory-utilization 0.95 --max-num-seqs 4 --max-num-batched-tokens 2048 --enforce-eager --language-model-only --kv-cache-dtype fp8 --attention-backend TRITON_ATTN --cpu-offload-gb $OFF --kv-offloading-backend native --kv-offloading-size 16
