# System One Extraction Challenge: facts (collected 12 Dec 2026)

Sources: the official page https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026 ,
the practice dataset card https://huggingface.co/datasets/interfaze-ai/system-one-extraction ,
the SOB repo https://github.com/JigsawStack/sob (copied to `third_party/sob`), and the organiser's Luma email.

## When / where
- **Sunday 13 Dec 2026, 11:00 AM – 7:00 PM IST**, in person at Lossfunk, Bengaluru. Max 40 attendees.
- **Submissions close at 6:00 PM IST.** Resubmit as often as you like before then.
- **Individual entries only**, no teams.
- Credits (Modal $250, Jarvislabs $300, Kimpton/EvalRouter eval credits, Google AI Studio) are added **only after check-in on Sunday**.

## The task
Post-train a model with **≤ 9B parameters** that reads a long document and returns JSON that fills a given JSON schema
with the right values. Aim for a 256K-token context window. It must work with the standard chat-completions API and return JSON.

## Evaluation
- Organisers load your weights and run them on a **private variant of SOB** (Structured Output Benchmark).
- Default runtime: **vLLM on one NVIDIA RTX PRO 6000**. If a custom inference setup is much faster, they can run that instead.
- **Overall score = 90% value accuracy + 10% end-to-end speed.** E2E time is capped at **5 s per request**.
- Ranking = SOB overall score (see `context/scoring.md` for exactly how SOB scores).
- Hidden sets use the same format as the practice set but **include layouts and document types not in the practice set**.
  So do not over-fit to the practice layouts.

## Data rules
- **Any dataset is allowed, including synthetic. The only banned dataset is SOB itself** (`interfaze-ai/sob`).
- The practice set (`interfaze-ai/system-one-extraction`) is allowed.
- The hidden meetings are reworked from SOB's AMI meeting transcripts. Training on raw AMI corpus is a grey area: **ask the organisers before using it.**

## Practice set (in `data/practice/`)
| file | source | layouts | records | context length |
|---|---|---|---|---|
| text.jsonl | email order threads | order_thread | 30 | 3.6k–8.7k chars |
| image.jsonl | GST invoices + bank statements (OCR text) | classic_gst, modern, debit_credit_cols, ledger_long, narration_table | 70 | 0.7k–13k chars |
| audio.jsonl | phone calls + meetings (speaker transcripts) | order_call, support_call, ami | 30 | 3k–58k chars |

Many answers are **computed**, not copied: sums, counts, differences, "days between", the final PO after a cancellation,
a date given relative to the call date. Each field's `description` says what to compute.

## Submitting
1. Upload merged weights to a **public** Hugging Face repo.
2. Sign in to Interfaze (account `arushsharma536`, already created) → challenge page → submit the repo URL.
3. Wait for the benchmark; your rank shows on the live leaderboard.

## Reference leaderboard (shown on the challenge page)
GPT-5.4 (SOB leader): value accuracy overall 79.8% · text 82.5% · image 54.6% · audio 18.0% · overall score 87.0%.

## Prizes
1st: Mac mini + $3k Modal + final-stage interview at Interfaze + $8k Interfaze + $300 AI Studio.
2nd / 3rd: $1k Modal + $1k Interfaze + $300 AI Studio.
