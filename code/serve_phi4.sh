#!/bin/bash
# microsoft/phi-4, revision 2db69c1c3e91a05d2c64a3185acfbaf36f744e25, quantized to FP8 when loaded (vLLM 0.32.0)
VLLM_USE_FLASHINFER_SAMPLER=0 exec vllm serve microsoft/phi-4 --revision 2db69c1c3e91a05d2c64a3185acfbaf36f744e25 --quantization fp8 --served-model-name phi4 --port 8100 --max-model-len 16384 --gpu-memory-utilization 0.90 --max-num-seqs 4 --attention-backend TRITON_ATTN
