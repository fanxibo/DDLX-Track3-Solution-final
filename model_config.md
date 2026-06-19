# Model Configuration

## Backbone

- Model: `Qwen/Qwen2-VL-7B-Instruct`
- Recommended pinned revision: `eed13092ef92e448dd6875b2a00151bd3f7db0ac`
- Fine-tuned checkpoint: none
- Private weights: none

## Inference settings

- Decoding: deterministic generation with `do_sample=False`
- Maximum generated tokens: `200`
- Output schema: challenge-required JSON fields
- Coordinate range: `[1, 1000]`

## Notes

This repository uses a public open-source vision-language model and prompt-based inference. No training or fine-tuning is required for reproducing the included inference pipeline.
