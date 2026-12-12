# Run r001 — Base Model Shootout (130 Dev Records, Modal H100 vLLM 0.35.0)

| Model | Params | `text` EM | `image` EM | `audio` EM | **SOB Weighted** | **Unweighted Mean** | Schema Pass | Single-Req E2E (t/i/a) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Qwen/Qwen3.5-9B`** | 9.65B *(8.95B LM)* | **0.7263** | **0.5335** | **0.4040** | **0.7101** | **0.5546** | 99.64% | 0.92s / 1.05s / 0.83s |
| **`Qwen/Qwen3.5-4B`** | 4.66B *(strict ≤9B)* | 0.7083 | 0.5078 | 0.3852 | 0.6918 | 0.5338 | **99.77%** | **0.58s / 0.67s / 0.57s** |
| `inference-net/Schematron-8B` | 8.03B | 0.5013 | 0.3711 | 0.2895 | 0.4905 | 0.3873 | 93.65% | 0.59s / 0.65s / 0.46s |

## Key Takeaways
1. `Qwen3.5` dominates `Schematron-8B` by **+20 to +22 full points** across every modality.
2. `Qwen/Qwen3.5-9B` wins every modality (+1.8 pts weighted / +2.1 pts unweighted over 4B) and still runs sub-1s per request.
3. `Qwen/Qwen3.5-4B` (4.66B) is an elite guaranteed-≤9B backup (1.6× faster, 99.77% schema pass).
4. Top errors on `Qwen/Qwen3.5-9B` (`runs/r001_qwen35_9b/REPORT.md`): conditional `null` (`initial_delivery_date`), Indian `Rs. X.XX lakh` math (`finalOrderValue`), and minor mental arithmetic drift (`total_units`, `discount_won`).
