# Report for run `_smoke_g35_16k`

```json
{
  "modalities": {
    "image": {
      "leaf_value_em": 0.9398,
      "value_token_f1": 0.9511,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.8335,
      "strict_json_em": 0.375,
      "latency": {
        "n": 3,
        "api_errors": 0,
        "mean_s": 18.094,
        "p95_s": 19.198,
        "max_s": 19.629,
        "over_5s": 3
      }
    }
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.9398,
    "value_token_f1": 0.9511,
    "schema_compliance": 1.0,
    "hier_path_recall": 1.0,
    "path_set_f1": 1.0,
    "type_precision": 0.8335
  },
  "value_accuracy_unweighted_mean": 0.9398
}
```


## image  (3 records)

- value accuracy (leaf_value_em, weighted): **0.9398**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 3, 'api_errors': 0, 'mean_s': 18.094, 'p95_s': 19.198, 'max_s': 19.629, 'over_5s': 3}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis_smallest_line_taxable_value` (1) | ledger_long | `68.26` | `68.2` |
| `analysis.discount_total` (1) | ledger_long | `1655988.64` | `1655971.975` |
