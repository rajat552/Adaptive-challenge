"""Minimal inference example for SOC-Triage-LM LoRA adapter."""
import torch
from transformers import AutoProcessor, AutoModelForMultimodalLM
from peft import PeftModel

BASE_MODEL = "Qwen/Qwen3.5-4B"
ADAPTER_DIR = "."

processor = AutoProcessor.from_pretrained(BASE_MODEL)
base_model = AutoModelForMultimodalLM.from_pretrained(
    BASE_MODEL, torch_dtype=torch.bfloat16, device_map="auto"
)
model = PeftModel.from_pretrained(base_model, ADAPTER_DIR, is_trainable=False)
model.eval()

alert = (
    "Event: Linux sshd | Host: bastion-01 | Source IP: 185.220.101.44 | "
    "User: deploy | Details: 47 failed password attempts in 90s followed by 1 Accepted password"
)
messages = [{"role": "user", "content": [{"type": "text", "text": f"Analyze this SOC alert and return 7-field JSON:\n{alert}"}]}]
text_in = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True, enable_thinking=False)
inputs = processor(text=[text_in], return_tensors="pt").to(model.device)
with torch.no_grad():
    out = model.generate(**inputs, do_sample=False, max_new_tokens=512)
print(processor.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
