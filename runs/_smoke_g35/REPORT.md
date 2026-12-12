# Report for run `_smoke_g35`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.6667,
      "value_token_f1": 0.6667,
      "schema_compliance": 0.6667,
      "hier_path_recall": 0.6667,
      "path_set_f1": 0.6667,
      "type_precision": 0.6,
      "strict_json_em": 0.6667,
      "latency": {
        "n": 3,
        "api_errors": 0,
        "mean_s": 16.151,
        "p95_s": 15.328,
        "max_s": 20.075,
        "over_5s": 3
      }
    },
    "audio": {
      "leaf_value_em": 0.6667,
      "value_token_f1": 0.6667,
      "schema_compliance": 0.6667,
      "hier_path_recall": 0.6667,
      "path_set_f1": 0.6667,
      "type_precision": 0.6667,
      "strict_json_em": 0.6667,
      "latency": {
        "n": 3,
        "api_errors": 1,
        "mean_s": 5.683,
        "p95_s": 7.441,
        "max_s": 7.789,
        "over_5s": 2
      }
    },
    "image": {
      "leaf_value_em": 0.0,
      "value_token_f1": 0.0,
      "schema_compliance": 0.0,
      "hier_path_recall": 0.0,
      "path_set_f1": 0.0,
      "type_precision": 0.0,
      "strict_json_em": 0.0,
      "latency": {
        "n": 3,
        "api_errors": 0,
        "mean_s": 10.4,
        "p95_s": 10.442,
        "max_s": 10.709,
        "over_5s": 3
      }
    }
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.638,
    "value_token_f1": 0.638,
    "schema_compliance": 0.638,
    "hier_path_recall": 0.638,
    "path_set_f1": 0.638,
    "type_precision": 0.5758
  },
  "value_accuracy_unweighted_mean": 0.4445
}
```


## text  (3 records)

- value accuracy (leaf_value_em, weighted): **0.6667**
- schema compliance: 0.6667  |  not JSON: 1  |  schema failures: 0
- latency: {'n': 3, 'api_errors': 0, 'mean_s': 16.151, 'p95_s': 15.328, 'max_s': 20.075, 'over_5s': 3}

| field (wrong count) | layout | expected | got |
|---|---|---|---|

## audio  (3 records)

- value accuracy (leaf_value_em, weighted): **0.6667**
- schema compliance: 0.6667  |  not JSON: 1  |  schema failures: 0
- latency: {'n': 3, 'api_errors': 1, 'mean_s': 5.683, 'p95_s': 7.441, 'max_s': 7.789, 'over_5s': 2}

| field (wrong count) | layout | expected | got |
|---|---|---|---|

## image  (3 records)

- value accuracy (leaf_value_em, weighted): **0.0**
- schema compliance: 0.0  |  not JSON: 3  |  schema failures: 0
- latency: {'n': 3, 'api_errors': 0, 'mean_s': 10.4, 'p95_s': 10.442, 'max_s': 10.709, 'over_5s': 3}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
