from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = "../../model_store/qwen3"

MAX_NEW_TOKENS = 512
TEMPERATURE = 0.7