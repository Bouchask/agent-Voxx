from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM

from config import MODEL_PATH

print("Loading Qwen3...")

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True
)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH,
    device_map="auto",
    trust_remote_code=True
)

print("Qwen3 Loaded")