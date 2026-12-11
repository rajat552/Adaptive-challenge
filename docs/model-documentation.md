# Model Documentation — `SOC-Triage-LM`

- **Selected Base Model:** `google/gemma-3-4b-it` (4B parameters, text-only `SFT / Alignment`, `131,072` SFT context, `lora` & `full` supported, min `1,000` effective SFT rows).
- **Baseline Quantization & Hardware:** NF4 4-bit weights, FP32 compute, NVIDIA Tesla T4 (`rev 093f9f388b31de276ce2de164bdc2081324b9767`).
- **Planned Training:** Adaption AutoScientist SFT + LoRA (`batch_size="max"` = `8`, `max_iterations=3`, `target_win_rate=0.75`). Not yet executed.
- **Account & Budget Guardrail:** Free plan, `1,250` credits available, `0` spent, mandatory `≥ 350` credit reserve.
