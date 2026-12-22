#!/bin/bash
# Model servers of the second duty (vLLM 0.32.0). Set VLLM and MODELS to your own paths. Usage: serve_access.sh gemma4|phi4|qwen
V=${VLLM:-vllm}; M=${MODELS:-$HOME/models}
case $1 in
 gemma4) VLLM_USE_FLASHINFER_SAMPLER=0 exec $V serve $M/gemma-4-31B-it-FP8-dynamic --served-model-name gemma4 --port 8100 --max-model-len 16384 --gpu-memory-utilization 0.95 --max-num-seqs 4 --max-num-batched-tokens 2048 --enforce-eager --language-model-only --kv-cache-dtype fp8 --attention-backend TRITON_ATTN --cpu-offload-gb 6 --kv-offloading-backend native --kv-offloading-size 16;;
 qwen) VLLM_USE_FLASHINFER_SAMPLER=0 exec $V serve $M/Qwen3.8-27B-FP8 --served-model-name qwen --port 8100 --max-model-len 16384 --gpu-memory-utilization 0.95 --max-num-seqs 4 --max-num-batched-tokens 2048 --enforce-eager --language-model-only --kv-cache-dtype fp8 --attention-backend TRITON_ATTN --kv-offloading-backend native --kv-offloading-size 24;;
 phi4) HF_HUB_OFFLINE=1 VLLM_USE_FLASHINFER_SAMPLER=0 exec $V serve $M/phi-4 --quantization fp8 --served-model-name phi4 --port 8100 --max-model-len 16384 --gpu-memory-utilization 0.90 --max-num-seqs 4 --attention-backend TRITON_ATTN;;
esac
