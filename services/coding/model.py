from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM

MODEL_ID = "Qwen/Qwen2.5-Coder-14B"

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_ID,
    cache_dir="../../model_store/qwen_coder"
)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    cache_dir="../../model_store/qwen_coder",
    device_map="auto"
)