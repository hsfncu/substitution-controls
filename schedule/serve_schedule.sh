#!/bin/bash
# Model servers of the schedule comparison (vLLM 0.32.0, one 32 GB GPU). $1 = gemma4 | phi4
if [ "$1" = gemma4 ]; then exec vllm serve google/gemma-4-31B-it-qat-w4a16-ct --revision 52f3f65bc7a02d555763bc923bd1d9094898219d --served-model-name gemma4 --port 8100 --max-model-len 16384 --gpu-memory-utilization 0.95 --max-num-seqs 32 --language-model-only --attention-backend TRITON_ATTN
else exec vllm serve microsoft/phi-4 --revision 2db69c1c3e91a05d2c64a3185acfbaf36f744e25 --quantization fp8 --served-model-name phi4 --port 8100 --max-model-len 16384 --gpu-memory-utilization 0.90 --max-num-seqs 48 --attention-backend TRITON_ATTN; fi
