from model import model, tokenizer
from prompts import SYSTEM_PROMPT

def route(user_message):

    prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_message}\nAnswer:"

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    inputs = {
        k: v.to(model.device)
        for k, v in inputs.items()
    }

    print("Generating...")

    outputs = model.generate(
        **inputs,
        max_new_tokens=2,
        do_sample=False
    )

    print("Generated")

    result = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return result