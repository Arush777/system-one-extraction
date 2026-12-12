# Report for run `r005_field_diff_rpo_9b`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8667,
      "value_token_f1": 0.8718,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.0641,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 3.61,
        "mean_s": 0.12,
        "single_req_s": 0.635,
        "mean_out_tok": 110.6,
        "max_out_tok": 142,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.3971,
      "value_token_f1": 0.4933,
      "schema_compliance": 0.9,
      "hier_path_recall": 0.8227,
      "path_set_f1": 0.8403,
      "type_precision": 0.8905,
      "strict_json_em": 0.0667,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 20.41,
        "mean_s": 0.68,
        "single_req_s": 0.613,
        "mean_out_tok": 194.8,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.6094,
      "value_token_f1": 0.6477,
      "schema_compliance": 1.0,
      "hier_path_recall": 0.9881,
      "path_set_f1": 0.9811,
      "type_precision": 0.9149,
      "strict_json_em": 0.0,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 12.22,
        "mean_s": 0.175,
        "single_req_s": 0.853,
        "mean_out_tok": 159.2,
        "max_out_tok": 207,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.6132,
    "value_token_f1": 0.6562,
    "schema_compliance": 0.983,
    "hier_path_recall": 0.9619,
    "path_set_f1": 0.9601,
    "type_precision": 0.912
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8441,
    "value_token_f1": 0.8529,
    "schema_compliance": 0.9975,
    "hier_path_recall": 0.9951,
    "path_set_f1": 0.9953,
    "type_precision": 0.9219
  },
  "value_accuracy_unweighted_mean": 0.6244
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8667**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.61, 'mean_s': 0.12, 'single_req_s': 0.635, 'mean_out_tok': 110.6, 'max_out_tok': 142, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `120421.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `5206000.5` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `96600.12` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `20000.12` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `150600.5` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `560200.5` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `2000000.02` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `20020.57` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `2003200.12` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `8207.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1400000.1` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76500000.02` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `15000.1` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `255620.13` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2056000.22` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1046250.12` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `50200.8` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `850050.11` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `140220.5` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `1003060.12` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `4060050.56` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5400060.12` |
| `analysis.changedItemCount` (1) | order_thread | `2` | `3` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `731.3` | `731.1` |
| `analysis.discount_won` (1) | order_thread | `289.8` | `289.77` |
| `analysis.most_expensive_item` (1) | order_thread | `"Copper Armoured Cable 3.5C x 25 sqmm XLPE"` | `"White Cement Based Wall Putty 40kg"` |
| `analysis.changed_item_count` (1) | order_thread | `1` | `2` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `5009.04` |
| `computed_figures.total_units` (1) | order_thread | `262` | `362` |
| `analysis_total_units` (1) | order_thread | `623` | `723` |
| `analysisTotalUnits` (1) | order_thread | `539` | `449` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `350000.12` |
| `computed_figures_total_final_quantity` (1) | order_thread | `152` | `192` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `35010.1` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `136020.1` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `49` |
| `analysis.totalFinalQuantity` (1) | order_thread | `189` | `289` |
| `analysis.itemsChanged` (1) | order_thread | `1` | `2` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.3971**
- schema compliance: 0.9  |  not JSON: 1  |  schema failures: 2
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 20.41, 'mean_s': 0.68, 'single_req_s': 0.613, 'mean_out_tok': 194.8, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Having too many buttons on one remote control."` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (22) | ami | `"dislike"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (22) | ami | `"suggestion"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (22) | ami | `"question"` | `"<MISSING>"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"complex"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"not user friendly"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"Lithium battery"` | `"battery"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"plastic case material"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"make the buttons easy to press and accessible"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"make the device robust and not easily damaged"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"make the device easy to use"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Nick"` | `"SPEAKER_02"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Alastair"` | `"SPEAKER_00"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Nick"` | `"SPEAKER_02"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Fancy"` | `"fancy"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Technology"` | `"technology"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Robustness"` | `"robustness"` |
| `initial_design_discussions[].speaker_name` (7) | ami | `"Genevieve"` | `"SPEAKER_01"` |
| `initial_design_discussions[].speaker_name` (7) | ami | `"Poppy"` | `"SPEAKER_02"` |
| `initial_design_discussions[].speaker_name` (7) | ami | `"Poppy"` | `"SPEAKER_03"` |
| `initial_design_discussions[].speaker_role` (7) | ami | `"Marketing Expert"` | `"marketing expert"` |
| `initial_design_discussions[].speaker_role` (7) | ami | `"Industrial Designer"` | `"industrial designer"` |
| `initial_design_discussions[].speaker_role` (7) | ami | `"Industrial Designer"` | `"user interface designer"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"fashionable design"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"corporate identity"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"user-friendly buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"limited buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"programmability"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"easy to use for new users"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"comfortable to hold"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"discuss the other aspects in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"collect information about how to gather data from programme` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"<MISSING>"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"feel good"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT display"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"all yellow design"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, then clarified to be TV only for now"` | `"discussed"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, acknowledged as potentially conflicting with mul` | `"future idea"` |
| `design_suggestions[].discussion_status` (5) | ami | `"future idea"` | `"<MISSING>"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"No more use of teletext, focus on internet instead."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"Remote control will only be used for television, not for ot` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The image of the society must be recognizable in the produc` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled by company restrictions to TV remote only"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"no whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"digital pens"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"wireless laptops"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"shared network"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"strong teamwork"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"on time"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"creative"` |
| `team_self_assessment.new_ideas_generated[]` (4) | ami | `"new materials"` | `"pink titanium"` |
| `team_self_assessment.new_ideas_generated[]` (4) | ami | `"strawberry design"` | `"<MISSING>"` |
| `team_self_assessment.new_ideas_generated[]` (4) | ami | `"Hand Dynamo"` | `"<MISSING>"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"fashionable"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"ergonomic"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"simple"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"numbered buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"categorized channel buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"sliders/rollers"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of people find their remote controls ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% of people would spend more money on a better-looking re` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"75% of users zap a lot"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"rubber grip"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"double curved design"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"articulation for LCD display"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.6094**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 12.22, 'mean_s': 0.175, 'single_req_s': 0.853, 'mean_out_tok': 159.2, 'max_out_tok': 207, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.discount_total` (5) | ledger_long | `1655988.64` | `12500.05` |
| `analysis.discount_total` (5) | ledger_long | `0` | `10000.01` |
| `analysis.discount_total` (5) | modern | `0` | `1000.02` |
| `analysis.count_large_lines` (5) | ledger_long | `8` | `5` |
| `analysis.count_large_lines` (5) | ledger_long | `8` | `7` |
| `analysis.count_large_lines` (5) | ledger_long | `7` | `5` |
| `analysis.total_discount_given` (5) | ledger_long | `17640.42` | `10500.14` |
| `analysis.total_discount_given` (5) | ledger_long | `0` | `10000.5` |
| `analysis.total_discount_given` (5) | modern | `0` | `1000.05` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `34` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `24` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `33` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `64038019.61` | `119650.14` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `295427.81` | `226941.32` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `176841.22` | `470113.37` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `1001044.99` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `582000.06` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1437187.1` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `350200.12` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `420000.06` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `42` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `25` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `34` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `34` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `36` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `40` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `33390.38` | `32518.38` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `504606.88` | `520016.83` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `266228.48` | `2460080.27` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `11` | `9` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `8` | `7` |
| `analysis.lines_10k_or_more` (3) | modern | `4` | `5` |
| `computedFigures.discountTotal` (3) | ledger_long | `0` | `10000.03` |
| `computedFigures.discountTotal` (3) | classic_gst | `0` | `1000.02` |
| `computedFigures.discountTotal` (3) | classic_gst | `7808.05` | `10200.5` |
| `computed_figures.total_discount_given` (3) | modern | `0` | `100000` |
| `computed_figures.total_discount_given` (3) | modern | `0` | `14377.68` |
| `computed_figures.total_discount_given` (3) | classic_gst | `0` | `1000.29` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `282200.1` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `520000.12` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `416060.02` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `111227.51` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `142020.12` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `59200.92` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `65652.08` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `72458.39` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `129594.15` |
| `computed_figures.date_of_largest_debit` (3) | debit_credit_cols | `"2026-09-19"` | `"2026-09-02"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-10"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-24"` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1285005.76` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1318977.53` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `810000.12` |
| `computed_figures.debits_in_first_month` (3) | debit_credit_cols | `523180.18` | `1100000.1` |
| `computed_figures.debits_in_first_month` (3) | narration_table | `1531928.39` | `339997.81` |
| `computed_figures.debits_in_first_month` (3) | narration_table | `579727.62` | `500000.62` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `170657.37` | `125261.34` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `141161.38` | `130361.44` |
| `computed_figures.total_atm_withdrawals` (3) | narration_table | `117977.2` | `110977.2` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `237693.65` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `480301.49` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `308466.18` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `103520.61` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `60200.12` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `56600.51` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `61303.47` | `31276.47` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `136522.5` | `110086.47` |
| `analysis.atm_withdrawal_total` (3) | narration_table | `170522.65` | `139782.43` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `196400.11` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `42000.06` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `68620.02` |
| `computed_figures.charges_total` (3) | debit_credit_cols | `463.96` | `463.95` |
| `computed_figures.charges_total` (3) | narration_table | `522.52` | `374.22` |
| `computed_figures.charges_total` (3) | narration_table | `439.48` | `362.33` |
