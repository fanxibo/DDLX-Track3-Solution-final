# Reproducibility Instructions

This document describes how to reproduce the inference pipeline and generate the Codabench-style prediction archive.

## 1. Environment setup

Create a clean Python environment and install the required packages:

```bash
conda create -n ddl_env python=3.10 -y
conda activate ddl_env
pip install -r requirements.txt
```

A CUDA-capable GPU is recommended for running the model. If your platform requires a specific CUDA build of PyTorch, install the appropriate PyTorch package first, then install the remaining packages from `requirements.txt`.

## 2. Model

This repository uses the public open-source backbone:

```text
Qwen/Qwen2-VL-7B-Instruct
```

For reproducibility, the model revision is pinned to:

```text
eed13092ef92e448dd6875b2a00151bd3f7db0ac
```

The revision is passed directly to `from_pretrained` in `src/inference.py` and also in `run.sh`.

## 3. Dataset layout

Place the challenge images in the following directory:

```text
./image/
```

Example repository layout:

```text
DDLX-Track3-Solution/
├── image/
│   ├── 000001.jpg
│   ├── 000002.jpg
│   └── ...
├── run.sh
├── requirements.txt
└── src/
    └── inference.py
```

## 4. Run inference

Recommended command:

```bash
bash run.sh ./image ./results.zip
```

Equivalent direct command:

```bash
python src/inference.py \
  --image_dir ./image \
  --output_zip ./results.zip \
  --model_name Qwen/Qwen2-VL-7B-Instruct \
  --revision eed13092ef92e448dd6875b2a00151bd3f7db0ac
```

If the model files have already been downloaded locally, you can run:

```bash
python src/inference.py \
  --image_dir ./image \
  --output_zip ./results.zip \
  --model_name Qwen/Qwen2-VL-7B-Instruct \
  --revision eed13092ef92e448dd6875b2a00151bd3f7db0ac \
  --local_files_only
```

The script supports resuming. If `results.zip` already exists, images with existing `json/<image_stem>.json` entries will be skipped. To regenerate from scratch, remove the old archive first:

```bash
rm -f ./results.zip
bash run.sh ./image ./results.zip
```

## 5. Output format

The output zip must contain a `json/` directory, with one JSON file per image:

```text
results.zip
└── json/
    ├── 000001.json
    ├── 000002.json
    └── ...
```

Each JSON file must include:

- `Bounding boxes`
- `Visible forgery traces`
- `Classification result`

The classification value is `fake` or `real`. Bounding boxes are either `None` or a list of `[x1, y1, x2, y2]` boxes using coordinates in `[1, 1000]`.

## 6. Validate the archive

After inference, run:

```bash
python scripts/check_submission_format.py ./results.zip
```

The checker verifies that the zip contains JSON files under `json/` and that each JSON file has the required challenge fields.

## 7. Included artifact

The repository may include a `results.zip` file as a reference artifact. Organizers may either inspect that file directly or regenerate it from the provided code and instructions.

## 8. Verification checklist

Before sending this repository to organizers, verify the following:

1. `src/inference.py` is the intended reproducible inference entry.
2. The documented output filename is `results.zip`.
3. `run.sh` calls `src/inference.py` with `--output_zip ./results.zip` and the pinned Qwen revision.
4. The generated zip structure is `json/*.json`.
5. No personal absolute paths remain in the code or documentation.
6. The model name and pinned revision are documented consistently.
