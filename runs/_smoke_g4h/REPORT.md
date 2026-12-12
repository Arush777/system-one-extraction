# Report for run `_smoke_g4h`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 1.0,
      "value_token_f1": 1.0,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9333,
      "strict_json_em": 1.0,
      "latency": {
        "n": 3,
        "api_errors": 3,
        "mean_s": 1.405,
        "p95_s": 1.402,
        "max_s": 1.446,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.0,
      "value_token_f1": 0.0,
      "schema_compliance": 0.0,
      "hier_path_recall": 0.0,
      "path_set_f1": 0.0,
      "type_precision": 0.0,
      "strict_json_em": 0.0,
      "latency": {
        "n": 3,
        "api_errors": 3,
        "mean_s": 1.273,
        "p95_s": 1.245,
        "max_s": 1.41,
        "over_5s": 0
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
        "api_errors": 3,
        "mean_s": 1.357,
        "p95_s": 1.362,
        "max_s": 1.376,
        "over_5s": 0
      }
    }
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.9325,
    "value_token_f1": 0.9325,
    "schema_compliance": 0.9325,
    "hier_path_recall": 0.9325,
    "path_set_f1": 0.9325,
    "type_precision": 0.8703
  },
  "value_accuracy_unweighted_mean": 0.3333
}
```


## text  (3 records)

- value accuracy (leaf_value_em, weighted): **1.0**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 3, 'api_errors': 3, 'mean_s': 1.405, 'p95_s': 1.402, 'max_s': 1.446, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|

## audio  (3 records)

- value accuracy (leaf_value_em, weighted): **0.0**
- schema compliance: 0.0  |  not JSON: 3  |  schema failures: 0
- latency: {'n': 3, 'api_errors': 3, 'mean_s': 1.273, 'p95_s': 1.245, 'max_s': 1.41, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|

## image  (3 records)

- value accuracy (leaf_value_em, weighted): **0.0**
- schema compliance: 0.0  |  not JSON: 3  |  schema failures: 0
- latency: {'n': 3, 'api_errors': 3, 'mean_s': 1.357, 'p95_s': 1.362, 'max_s': 1.376, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
