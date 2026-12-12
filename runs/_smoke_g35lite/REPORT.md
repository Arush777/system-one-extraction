# Report for run `_smoke_g35lite`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.85,
      "value_token_f1": 0.85,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.95,
      "strict_json_em": 0.5,
      "latency": {
        "n": 2,
        "api_errors": 0,
        "mean_s": 1.123,
        "p95_s": 1.123,
        "max_s": 1.124,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.5635,
      "value_token_f1": 0.5913,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.8175,
      "strict_json_em": 0.0,
      "latency": {
        "n": 2,
        "api_errors": 0,
        "mean_s": 0.958,
        "p95_s": 0.94,
        "max_s": 0.976,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.6909,
      "value_token_f1": 0.7583,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9136,
      "strict_json_em": 0.0,
      "latency": {
        "n": 2,
        "api_errors": 0,
        "mean_s": 1.197,
        "p95_s": 1.105,
        "max_s": 1.289,
        "over_5s": 0
      }
    }
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8361,
    "value_token_f1": 0.8397,
    "schema_compliance": 1.0,
    "hier_path_recall": 1.0,
    "path_set_f1": 1.0,
    "type_precision": 0.9452
  },
  "value_accuracy_unweighted_mean": 0.7015
}
```


## text  (2 records)

- value accuracy (leaf_value_em, weighted): **0.85**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 2, 'api_errors': 0, 'mean_s': 1.123, 'p95_s': 1.123, 'max_s': 1.124, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.finalOrderValue` (1) | order_thread | `1986629.7` | `196883.33` |
| `analysis.totalUnits` (1) | order_thread | `158` | `156` |
| `analysis.changedItemCount` (1) | order_thread | `2` | `3` |

## audio  (2 records)

- value accuracy (leaf_value_em, weighted): **0.5635**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 2, 'api_errors': 0, 'mean_s': 0.958, 'p95_s': 0.94, 'max_s': 0.976, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `deliveryDate` (1) | order_call | `"2026-02-02"` | `null` |
| `orderTotal` (1) | order_call | `7705073` | `770873` |
| `computedFigures.advanceAmount` (1) | order_call | `770507.3` | `77087.3` |
| `computedFigures.daysUntilDelivery` (1) | order_call | `21` | `null` |
| `analysis.finalItemCount` (1) | order_call | `5` | `4` |
| `analysis.totalQuantity` (1) | order_call | `237` | `235` |
| `analysis.advanceAmount` (1) | order_call | `null` | `0` |

## image  (2 records)

- value accuracy (leaf_value_em, weighted): **0.6909**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 2, 'api_errors': 0, 'mean_s': 1.197, 'p95_s': 1.105, 'max_s': 1.289, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis_tax_on_18_percent_lines` (1) | ledger_long | `267067.31` | `266423.81` |
| `analysis_largest_line_description` (1) | ledger_long | `"Electrical Wiring Installation Work for Office Premises"` | `"Electrical Wiring Installation Work for Office\nPremises"` |
| `analysis_smallest_line_taxable_value` (1) | ledger_long | `68.26` | `68.2` |
| `computedFiguresTaxOn18PercentLines` (1) | ledger_long | `225488.12` | `218556.12` |
| `computedFiguresHighestRateTaxableValue` (1) | ledger_long | `402334.07` | `393963.02` |
| `computedFiguresLines10kOrMore` (1) | ledger_long | `9` | `11` |
| `computedFiguresLowRateTaxableTotal` (1) | ledger_long | `344296.41` | `328383.14` |
