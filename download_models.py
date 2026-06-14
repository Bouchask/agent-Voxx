from huggingface_hub import snapshot_download
import os

MODELS = [
    ("qwen3", "Qwen/Qwen3-14B"),
    ("qwen_coder", "Qwen/Qwen2.5-Coder-14B"),
    ("qwen_vl", "Qwen/Qwen2.5-VL-3B-Instruct"),
    ("bge", "BAAI/bge-m3"),
    ("flux", "black-forest-labs/FLUX.1-schnell"),
]

BASE_DIR = "./model_store"

os.makedirs(BASE_DIR, exist_ok=True)

for folder, repo in MODELS:

    target = os.path.join(BASE_DIR, folder)

    print(f"\nDownloading {repo}")

    snapshot_download(
        repo_id=repo,
        local_dir=target,
        local_dir_use_symlinks=False,
        ignore_patterns=[
            "*.msgpack",
            "*.h5",
            "*.ot",
        ]
    )

    print(f"Done -> {target}")

print("ALL DONE")