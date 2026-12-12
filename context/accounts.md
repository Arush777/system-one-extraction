# Accounts status (checked in the browser on 12 Dec 2026)

All accounts use the same Gmail as Luma (required by the organisers).

| Service | Status | Notes |
|---|---|---|
| Interfaze.ai | ✅ signed up, username `arushsharma536` | Used to submit the HF repo URL. Playground at interfaze.ai/dashboard/playground |
| EvalRouter (Kimpton evals) | ✅ signed up, "Arush Sharma's Workspace", $5 shown | Home page has "Copy setup prompt" for coding agents (installs its CLI) |
| Modal | ✅ workspace `arushsharma536`, **$251 credits showing (12 Dec evening)** | ⚠️ **Arush must add a payment method himself** (banner "Add payment method"). Not charged. |
| Modal credit form | ✅ submitted 12 Dec | Credits already applied ($251 on the dashboard). Still unknown whether they work without a payment method; test with a tiny job |
| Jarvislabs | ✗ not set up | Sign up with the same Gmail. CLI `jl` is installed in `.venv`. Attendee credit $300 (how it arrives: ask at check-in). Cards only. **Wallet at zero = all data deleted.** |
| Hugging Face | ? | Need a **write** token for pushing weights: `hf auth login`, `modal secret create huggingface HF_TOKEN=...`, and `HF_TOKEN=` in `.env` (for Jarvislabs) |
| Google AI Studio | ? | Need `GEMINI_API_KEY` for synthetic data (`scripts/gen_synthetic.py`) |

Agents never type passwords, card numbers or API keys into websites. Arush does that.
