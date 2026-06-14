from diffusers import FluxPipeline
import torch

pipe = FluxPipeline.from_pretrained(
    "black-forest-labs/FLUX.1-schnell",
    cache_dir="../../model_store/flux",
    torch_dtype=torch.float16
)

pipe.enable_model_cpu_offload()