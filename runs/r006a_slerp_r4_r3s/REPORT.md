# Report for run `r006a_slerp_r4_r3s`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8872,
      "value_token_f1": 0.8923,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.0641,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 3.57,
        "mean_s": 0.119,
        "single_req_s": 0.632,
        "mean_out_tok": 110.8,
        "max_out_tok": 141,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.4112,
      "value_token_f1": 0.4972,
      "schema_compliance": 0.8667,
      "hier_path_recall": 0.7991,
      "path_set_f1": 0.8163,
      "type_precision": 0.8619,
      "strict_json_em": 0.0667,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 20.55,
        "mean_s": 0.685,
        "single_req_s": 0.566,
        "mean_out_tok": 191.1,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.6488,
      "value_token_f1": 0.6843,
      "schema_compliance": 1.0,
      "hier_path_recall": 0.9881,
      "path_set_f1": 0.9811,
      "type_precision": 0.9111,
      "strict_json_em": 0.0547,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 12.28,
        "mean_s": 0.175,
        "single_req_s": 0.812,
        "mean_out_tok": 157.4,
        "max_out_tok": 210,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.6454,
    "value_token_f1": 0.6848,
    "schema_compliance": 0.9774,
    "hier_path_recall": 0.9579,
    "path_set_f1": 0.956,
    "type_precision": 0.9046
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8653,
    "value_token_f1": 0.8737,
    "schema_compliance": 0.9967,
    "hier_path_recall": 0.9946,
    "path_set_f1": 0.9947,
    "type_precision": 0.9211
  },
  "value_accuracy_unweighted_mean": 0.6491
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8872**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.57, 'mean_s': 0.119, 'single_req_s': 0.632, 'mean_out_tok': 110.8, 'max_out_tok': 141, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `120360.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `5000000.52` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `96200.58` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `20000.12` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `150000.12` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `550200.12` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `1966000.12` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `18200.17` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1600000.12` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `6407.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1400000.12` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76500000.12` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `10160.12` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `254500.18` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2046000.12` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1046000.52` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `58205.2` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `800000.13` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `140500.85` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `700000.12` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `3870073.86` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5437900.12` |
| `analysis.changedItemCount` (1) | order_thread | `2` | `3` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `731.3` | `731.1` |
| `analysis.discount_won` (1) | order_thread | `289.8` | `289.71` |
| `analysis.most_expensive_item` (1) | order_thread | `"Copper Armoured Cable 3.5C x 25 sqmm XLPE"` | `"White Cement Based Wall Putty 40kg"` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `5009.04` |
| `analysisTotalUnits` (1) | order_thread | `539` | `439` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `272090.12` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `30290.14` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `130000.16` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `50` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.4112**
- schema compliance: 0.8667  |  not JSON: 2  |  schema failures: 2
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 20.55, 'mean_s': 0.685, 'single_req_s': 0.566, 'mean_out_tok': 191.1, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Having four different buttons to turn on the TV and multime` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"A device to help find the remote and keeping the TV-related` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"Whether the remote control will be for TV only or include v` |
| `design_feedback[].feedback_items[].type` (23) | ami | `"dislike"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (23) | ami | `"suggestion"` | `"question"` |
| `design_feedback[].feedback_items[].type` (23) | ami | `"question"` | `"<MISSING>"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"not user friendly"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"boring"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"Lithium battery"` | `"lithium battery"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"plastic case with special color"` |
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
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"user-friendly"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"basic TV functions"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"programmable buttons"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"interchangeable fascias"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"illumination for visibility in dark rooms"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"discuss the other aspects in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"collect information about the contents"` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"<MISSING>"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"feel good"` |
| `team_self_assessment.new_ideas_generated[]` (5) | ami | `"location finding"` | `"location finder"` |
| `team_self_assessment.new_ideas_generated[]` (5) | ami | `"new materials"` | `"hand dynamo for energy generation"` |
| `team_self_assessment.new_ideas_generated[]` (5) | ami | `"strawberry design"` | `"pink titanium"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT display"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"whistle function"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"No more use of teletext function, focus on internet instead` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"Remote control will only be used for television, not for ot` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The remote control must have a recognizable image of the so` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled for creativity by the company itself in restricting` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"no whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"digital pens were pretty cool"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"laptops for receiving everything were wireless and handy"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"shared network for putting all of the information"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"strong teamwork"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"on time"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"good communication"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"organic shape"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"fashionable and trendy"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"ergonomic"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"numbered buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"categorized buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"sliders"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of users find current remotes ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% would spend more on a better-looking remote"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"50% of users only use 10% of the buttons"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"rubber grip"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"double curved design"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"articulation"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"budget constraints"` |
| `technical_challenges[]` (4) | ami | `"Cost of including a lot of technology like speech recogniti` | `"how to gather information about the contents"` |
| `technical_challenges[]` (4) | ami | `"Compatibility of speech interface with a trendy, slim remot` | `"how to browse by contents"` |
| `technical_challenges[]` (4) | ami | `"Technical difficulty of browsing by content compared to bro` | `"<MISSING>"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"infrared transmission only (no receiver in remote)"` | `"infrared transmission only"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"cost-effectiveness"` | `"no receiving capabilities"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"remote control should manage functions/menus internally (no` | `"budget constraints"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.6488**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 12.28, 'mean_s': 0.175, 'single_req_s': 0.812, 'mean_out_tok': 157.4, 'max_out_tok': 210, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `42` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `27` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `36` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `33390.38` | `32526.38` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `504606.88` | `569416.99` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `266228.48` | `2464080.27` |
| `analysis.count_large_lines` (4) | ledger_long | `8` | `5` |
| `analysis.count_large_lines` (4) | ledger_long | `8` | `7` |
| `analysis.count_large_lines` (4) | ledger_long | `7` | `6` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `64038019.61` | `160159.94` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `295427.81` | `216190.92` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `176841.22` | `473251.67` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `953022.39` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `500000.12` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1339157.1` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `390290.15` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `420000.12` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `303090.15` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `530370.12` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `410000.11` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `159250.12` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `240050.12` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `71010.97` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `65952.08` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `72458.39` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `196004.05` |
| `computed_figures.date_of_largest_debit` (3) | debit_credit_cols | `"2026-09-19"` | `"2026-09-02"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-10"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-24"` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1236805.64` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1269447.63` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `552000.12` |
| `analysis.debits_5000_or_more` (3) | debit_credit_cols | `34` | `42` |
| `analysis.debits_5000_or_more` (3) | narration_table | `31` | `35` |
| `analysis.debits_5000_or_more` (3) | narration_table | `30` | `47` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `170657.37` | `136689.31` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `141161.38` | `130354.38` |
| `computed_figures.total_atm_withdrawals` (3) | narration_table | `117977.2` | `128977.2` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `337789.67` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `507561.41` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `565468.32` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `153050.51` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `140090.12` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `140000.02` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `61303.47` | `43296.47` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `136522.5` | `110016.43` |
| `analysis.atm_withdrawal_total` (3) | narration_table | `170522.65` | `150724.33` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `289000.12` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `60016.15` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `173050.12` |
| `computed_figures.charges_total` (3) | debit_credit_cols | `463.96` | `464.05` |
| `computed_figures.charges_total` (3) | narration_table | `522.52` | `384.34` |
| `computed_figures.charges_total` (3) | narration_table | `439.48` | `362.42` |
| `analysis.transactions_10k_or_more` (3) | debit_credit_cols | `41` | `35` |
| `analysis.transactions_10k_or_more` (3) | narration_table | `47` | `40` |
| `analysis.transactions_10k_or_more` (3) | narration_table | `43` | `42` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `142000.12` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `122050.52` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `200000.12` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `535273.49` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1049817` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `1192580.41` |
| `analysis.chargesTotal` (3) | debit_credit_cols | `308.08` | `298.01` |
| `analysis.chargesTotal` (3) | narration_table | `339.4` | `339.34` |
| `analysis.chargesTotal` (3) | narration_table | `480.38` | `420.67` |
| `delivery_address` (2) | ledger_long | `null` | `"<MISSING>"` |
| `delivery_address` (2) | classic_gst | `null` | `"<MISSING>"` |
| `analysis.discount_total` (2) | ledger_long | `1655988.64` | `11111.81` |
| `analysis.discount_total` (2) | classic_gst | `415.18` | `0` |
| `analysis.total_discount_given` (2) | ledger_long | `17640.42` | `234903.2` |
| `analysis.total_discount_given` (2) | classic_gst | `21.71` | `21.4` |
