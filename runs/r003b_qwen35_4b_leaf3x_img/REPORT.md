# Report for run `r003b_qwen35_4b_leaf3x_img`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8769,
      "value_token_f1": 0.881,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.1026,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 2.32,
        "mean_s": 0.077,
        "single_req_s": 0.39,
        "mean_out_tok": 111,
        "max_out_tok": 141,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.3875,
      "value_token_f1": 0.454,
      "schema_compliance": 0.8667,
      "hier_path_recall": 0.7782,
      "path_set_f1": 0.8069,
      "type_precision": 0.8619,
      "strict_json_em": 0.0667,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 12.78,
        "mean_s": 0.426,
        "single_req_s": 0.371,
        "mean_out_tok": 187.4,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.5724,
      "value_token_f1": 0.6025,
      "schema_compliance": 0.9403,
      "hier_path_recall": 0.9284,
      "path_set_f1": 0.9214,
      "type_precision": 0.8581,
      "strict_json_em": 0.0149,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 7.83,
        "mean_s": 0.112,
        "single_req_s": 0.523,
        "mean_out_tok": 157.2,
        "max_out_tok": 207,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.5882,
    "value_token_f1": 0.6205,
    "schema_compliance": 0.9371,
    "hier_path_recall": 0.914,
    "path_set_f1": 0.9141,
    "type_precision": 0.8688
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8518,
    "value_token_f1": 0.8586,
    "schema_compliance": 0.9942,
    "hier_path_recall": 0.9915,
    "path_set_f1": 0.9919,
    "type_precision": 0.9188
  },
  "value_accuracy_unweighted_mean": 0.6123
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8769**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 2.32, 'mean_s': 0.077, 'single_req_s': 0.39, 'mean_out_tok': 111, 'max_out_tok': 141, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `119366.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `4500990.8` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `100000.14` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `17000.14` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `130000.5` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `430000.82` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `1965000.62` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `18000.11` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1600000.14` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `6500.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1410000.24` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76450000.53` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `11000.15` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `253700.97` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2050000.84` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1100000.22` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `75000.8` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `1000000.13` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `140000.6` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `1190000.15` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `3850134.6` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5000000.14` |
| `analysis.cancelledItemsValue` (1) | order_thread | `3916.4` | `0` |
| `computed_figures_total_units` (1) | order_thread | `141` | `181` |
| `computed_figures_total_final_quantity` (1) | order_thread | `267` | `265` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `637.5` | `638.75` |
| `computed_figures_highest_priced_item` (1) | order_thread | `"Cuplock Scaffolding Rental per Set"` | `"Cuplock Scaffolding Rental per Set - 2 Month"` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `5018.84` |
| `analysis.total_units` (1) | order_thread | `497` | `457` |
| `analysis_total_units` (1) | order_thread | `623` | `723` |
| `analysisTotalUnits` (1) | order_thread | `539` | `518` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `250000.24` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `30000.14` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `150000.55` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `50` |
| `analysis.totalFinalQuantity` (1) | order_thread | `189` | `187` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.3875**
- schema compliance: 0.8667  |  not JSON: 2  |  schema failures: 2
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 12.78, 'mean_s': 0.426, 'single_req_s': 0.371, 'mean_out_tok': 187.4, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Too many buttons on one remote."` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"Having to press multiple buttons to turn on TV."` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"Combine all functions into one remote."` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"question"` | `"suggestion"` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"suggestion"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"suggestion"` | `"<MISSING>"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"complex"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"boring"` |
| `key_discussion_points[]` (8) | ami | `"Need for neat features to justify the price"` | `"The remote control needs to be trendy and attractive."` |
| `key_discussion_points[]` (8) | ami | `"Consideration of color options beyond basic grey or black"` | `"It should have a gimmick like a whistle feature."` |
| `key_discussion_points[]` (8) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"The remote control should be slim but not too small."` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"Make the buttons easy to press and accessible."` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"Ensure the remote is robust and won't get damaged easily."` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"Reduce the number of buttons to avoid confusion."` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Fancy"` | `"fanciness"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Technology"` | `"technology"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Robustness"` | `"robustness"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"user-friendly"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"fashionable"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"clear corporate identity"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"basic TV functions"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"programmable buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"noise detection feedback"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"interchangeable facias"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"light up in dark rooms"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Alastair"` | `"Nick"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Nick"` | `"Robin"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Louisa"` | `"Robin"` |
| `design_suggestions[].discussion_status` (6) | ami | `"agreed"` | `"discussed"` |
| `design_suggestions[].discussion_status` (6) | ami | `"discussed, then clarified to be TV only for now"` | `"future idea"` |
| `design_suggestions[].discussion_status` (6) | ami | `"discussed, acknowledged as potentially conflicting with mul` | `"discussed"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"discuss the design in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"collect information about the content and channels"` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"<MISSING>"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT display"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"whistling"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"Don't use teletext anymore."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"The remote control will only be used for television."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The remote control should be yellow."` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"team work is strong"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"creative ideas"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"good communication"` |
| `team_self_assessment.new_ideas_generated[]` (4) | ami | `"new materials"` | `"hand dynamo for energy production"` |
| `team_self_assessment.new_ideas_generated[]` (4) | ami | `"strawberry design"` | `"<MISSING>"` |
| `team_self_assessment.new_ideas_generated[]` (4) | ami | `"Hand Dynamo"` | `"<MISSING>"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"organic shape"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"few buttons"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"fashionable"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"categorizing channels"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"numbered buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"keyboard commands"` |
| `design_feedback[].speaker_id` (4) | ami | `"SPEAKER_00"` | `"SPEER_00"` |
| `design_feedback[].speaker_id` (4) | ami | `"SPEAKER_03"` | `"<MISSING>"` |
| `design_feedback[].speaker_id` (4) | ami | `"SPEAKER_02"` | `"<MISSING>"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of users find current remotes ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% of users would spend more on a better-looking remote"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"50% of users only use 10% of buttons"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"rubber grip"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"LCD display"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"double curved design"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"plastic"` | `"plastic case"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"single curve, solid unit"` | `"LCD display retained but with single curve design"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"removed"` | `"single curved design with articulation"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"cost constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"cost constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"cost constraints"` |
| `technical_challenges[]` (4) | ami | `"Cost of including a lot of technology like speech recogniti` | `"gathering information about the content"` |
| `technical_challenges[]` (4) | ami | `"Compatibility of speech interface with a trendy, slim remot` | `"browsing by content is tricky"` |
| `technical_challenges[]` (4) | ami | `"Technical difficulty of browsing by content compared to bro` | `"speech recognition might be expensive"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"infrared transmission only (no receiver in remote)"` | `"infrared transmission only"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"cost-effectiveness"` | `"no receiving functionality"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"remote control should manage functions/menus internally (no` | `"cost constraints"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.5724**
- schema compliance: 0.9403  |  not JSON: 0  |  schema failures: 4
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 7.83, 'mean_s': 0.112, 'single_req_s': 0.523, 'mean_out_tok': 157.2, 'max_out_tok': 207, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_top_rate` (5) | ledger_long | `33390.38` | `33151.97` |
| `analysis.taxable_at_top_rate` (5) | ledger_long | `504606.88` | `575144.45` |
| `analysis.taxable_at_top_rate` (5) | ledger_long | `266228.48` | `246350.82` |
| `analysis.count_large_lines` (5) | ledger_long | `8` | `6` |
| `analysis.count_large_lines` (5) | ledger_long | `8` | `7` |
| `analysis.count_large_lines` (5) | ledger_long | `7` | `6` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `64038019.61` | `159770.51` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `295427.81` | `286404.77` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `176841.22` | `416793.26` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `39` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `30` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `32` |
| `computedFigures.lowRateTaxableTotal` (4) | ledger_long | `73787701.63` | `738780.97` |
| `computedFigures.lowRateTaxableTotal` (4) | classic_gst | `1440920.02` | `1140920.02` |
| `computedFigures.lowRateTaxableTotal` (4) | classic_gst | `0` | `14672.55` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `977271.99` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `600000.18` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1377927.31` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `390000.05` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1000000.05` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `460000.65` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `39` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `30` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `39` |
| `computed_figures.charges_total` (4) | debit_credit_cols | `463.96` | `464.45` |
| `computed_figures.charges_total` (4) | narration_table | `200.65` | `250.65` |
| `computed_figures.charges_total` (4) | narration_table | `522.52` | `404.32` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `39` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `36` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `46` |
| `analysis_lines_taxed_5_or_less` (3) | ledger_long | `6` | `5` |
| `analysis_lines_taxed_5_or_less` (3) | ledger_long | `6` | `7` |
| `analysis_lines_taxed_5_or_less` (3) | classic_gst | `0` | `4` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `11` | `9` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `8` | `7` |
| `analysis.lines_10k_or_more` (3) | modern | `4` | `3` |
| `analysis.tax_on_18_percent_lines` (3) | ledger_long | `827465.6` | `877465.6` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4431.31` | `24618.4` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4619.99` | `25666.6` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `290000.11` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `500000.01` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `450000.05` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `135000.52` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `201279.91` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `120000.03` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `62836.08` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `72457.49` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `219189.95` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1267005.76` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1312498.13` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `700000.05` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `170657.37` | `137758.96` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `141161.38` | `122421.38` |
| `computed_figures.total_atm_withdrawals` (3) | narration_table | `117977.2` | `117977.1` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `307520.45` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `550500.35` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `400000.01` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `110000.01` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `120000.55` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `120000.85` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `61303.47` | `61297.47` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `136522.5` | `102525.43` |
| `analysis.atm_withdrawal_total` (3) | narration_table | `170522.65` | `139885.28` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `190000.93` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `100000.85` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `150000.03` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `120000.03` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `130000.02` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `220000.33` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `557273.58` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1056463.82` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `872550.2` |
| `delivery_address` (2) | ledger_long | `null` | `"<MISSING>"` |
| `delivery_address` (2) | classic_gst | `null` | `"<MISSING>"` |
