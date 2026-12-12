# Report for run `r002_qwen35_9b_sft`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8705,
      "value_token_f1": 0.8776,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.0641,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 3.67,
        "mean_s": 0.122,
        "single_req_s": 0.636,
        "mean_out_tok": 110.6,
        "max_out_tok": 141,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.416,
      "value_token_f1": 0.5248,
      "schema_compliance": 0.9667,
      "hier_path_recall": 0.8885,
      "path_set_f1": 0.9053,
      "type_precision": 0.9619,
      "strict_json_em": 0.0667,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 20.78,
        "mean_s": 0.693,
        "single_req_s": 0.551,
        "mean_out_tok": 197.5,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.6048,
      "value_token_f1": 0.6407,
      "schema_compliance": 0.9851,
      "hier_path_recall": 0.9744,
      "path_set_f1": 0.9679,
      "type_precision": 0.9034,
      "strict_json_em": 0.0249,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 12.54,
        "mean_s": 0.179,
        "single_req_s": 0.818,
        "mean_out_tok": 156.6,
        "max_out_tok": 207,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.6139,
    "value_token_f1": 0.6577,
    "schema_compliance": 0.9843,
    "hier_path_recall": 0.9638,
    "path_set_f1": 0.9622,
    "type_precision": 0.9164
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8479,
    "value_token_f1": 0.8588,
    "schema_compliance": 0.9985,
    "hier_path_recall": 0.9962,
    "path_set_f1": 0.9963,
    "type_precision": 0.9232
  },
  "value_accuracy_unweighted_mean": 0.6304
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8705**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.67, 'mean_s': 0.122, 'single_req_s': 0.636, 'mean_out_tok': 110.6, 'max_out_tok': 141, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `120426.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `4590000.2` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `96405.53` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `20000.5` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `150270.5` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `550007.12` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `2000000.04` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `18200.27` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1600070.12` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `5507.7` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1400050.52` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76490270.5` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `10190.12` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `254717.13` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2045000.82` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1056006.52` |
| `computed_figures_total_final_quantity` (2) | order_thread | `267` | `265` |
| `computed_figures_total_final_quantity` (2) | order_thread | `152` | `192` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `50177.24` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `1005075.17` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `160607.7` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `1003005.52` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `3910054.6` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5410050.2` |
| `analysis.changedItemCount` (1) | order_thread | `2` | `3` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `731.3` | `731.1` |
| `analysis.discount_won` (1) | order_thread | `289.8` | `289.71` |
| `analysis.most_expensive_item` (1) | order_thread | `"Copper Armoured Cable 3.5C x 25 sqmm XLPE"` | `"White Cement Based Wall Putty 40kg"` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `4992.84` |
| `analysis.total_units` (1) | order_thread | `497` | `457` |
| `analysis.discountWon` (1) | order_thread | `536.91` | `537.91` |
| `analysisTotalUnits` (1) | order_thread | `539` | `439` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `350000.52` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `29050.14` |
| `computed_figures.highest_priced_item` (1) | order_thread | `"On-Grid Solar Inverter 5kW Single Phase"` | `"Electrical Wiring Installation Work for Office Premises"` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `130007.1` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `50` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.416**
- schema compliance: 0.9667  |  not JSON: 1  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 20.78, 'mean_s': 0.693, 'single_req_s': 0.551, 'mean_out_tok': 197.5, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (23) | ami | `"Having four different buttons to press to actually turn on ` | `"Having four different buttons to turn on the TV and other f` |
| `design_feedback[].feedback_items[].description` (23) | ami | `"Include a device to help find lost remotes."` | `"A device to help find the remote."` |
| `design_feedback[].feedback_items[].description` (23) | ami | `"Do all remotes require batteries, or are there some that do` | `"Large buttons for easier use."` |
| `design_feedback[].feedback_items[].type` (20) | ami | `"suggestion"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (20) | ami | `"question"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (20) | ami | `"suggestion"` | `"<MISSING>"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"complex"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"not user friendly"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"Lithium battery"` | `"battery"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"plastic case material"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"make the buttons easy to press"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"make the remote robust so it won't get damaged easily"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"make the remote easy to use and see"` |
| `design_suggestions[].speaker_name` (7) | ami | `"Alastair"` | `"Louisa"` |
| `design_suggestions[].speaker_name` (7) | ami | `"Nick"` | `"Robin"` |
| `design_suggestions[].speaker_name` (7) | ami | `"Louisa"` | `"Robin"` |
| `initial_design_discussions[].speaker_name` (7) | ami | `"Genevieve"` | `"Poppy"` |
| `initial_design_discussions[].speaker_name` (7) | ami | `"Poppy"` | `"Tara"` |
| `initial_design_discussions[].speaker_name` (7) | ami | `"Poppy"` | `"Genevieve"` |
| `initial_design_discussions[].speaker_role` (7) | ami | `"Marketing Expert"` | `"Industrial Designer"` |
| `initial_design_discussions[].speaker_role` (7) | ami | `"Industrial Designer"` | `"User Interface Designer"` |
| `initial_design_discussions[].speaker_role` (7) | ami | `"Industrial Designer"` | `"Marketing Expert"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"fashionable design"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"corporate identity"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"user-friendly"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"Location finding"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"New materials"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"programmability"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"basic TV functions"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"locating device"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"interchangeable fascias"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Discuss technical points in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"Collect information about how to gather data from programs ` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"Draw a conceptual remote control"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"feels good"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT display"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"whistle function"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, then clarified to be TV only for now"` | `"future idea"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, acknowledged as potentially conflicting with mul` | `"discussed"` |
| `design_suggestions[].discussion_status` (5) | ami | `"future idea"` | `"<MISSING>"` |
| `target_characteristics[]` (5) | ami | `"marketable product"` | `"trendy"` |
| `target_characteristics[]` (5) | ami | `"trendy"` | `"original"` |
| `target_characteristics[]` (5) | ami | `"completely new style"` | `"user-friendly"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"No more use of teletext function, focus on internet instead` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"Remote control will only be used for television, not for ot` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The remote control must have a recognizable image of the so` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled for creativity by the company itself in restricting` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"no whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"digital pens"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"laptops for receiving everything"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"wireless laptops"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Good team work"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"On time"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Listened to everyone"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"organic shape"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"fashionable"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"ergonomic"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"Numbered buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"Category-based buttons (e.g., Movies, Documentaries)"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"<MISSING>"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of people find their remote controls ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% of people would spend more money on a remote that looks` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"75% of users say they zap a lot"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"double curved design with articulation"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"rubber grip"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"special colour case"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.6048**
- schema compliance: 0.9851  |  not JSON: 0  |  schema failures: 1
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 12.54, 'mean_s': 0.179, 'single_req_s': 0.818, 'mean_out_tok': 156.6, 'max_out_tok': 207, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_top_rate` (4) | ledger_long | `33390.38` | `32526.38` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `504606.88` | `578015.39` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `266228.48` | `4782694.82` |
| `analysis.count_large_lines` (4) | ledger_long | `8` | `6` |
| `analysis.count_large_lines` (4) | ledger_long | `7` | `6` |
| `analysis.count_large_lines` (4) | modern | `2` | `3` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `909952.01` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `385077.1` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1258707.02` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `580275.1` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `402570.14` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `55` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `32` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `37` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `66364.19` | `153496.01` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `170657.37` | `170695.2` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `141161.38` | `150392.33` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `40` | `52` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `38` | `52` |
| `computed_figures.count_large_debits` (4) | narration_table | `27` | `40` |
| `analysis.atm_withdrawal_total` (4) | debit_credit_cols | `61303.47` | `1222201.46` |
| `analysis.atm_withdrawal_total` (4) | debit_credit_cols | `136522.5` | `2450554.43` |
| `analysis.atm_withdrawal_total` (4) | narration_table | `170522.65` | `170261.21` |
| `computed_figures.charges_total` (4) | debit_credit_cols | `463.96` | `363.95` |
| `computed_figures.charges_total` (4) | narration_table | `200.65` | `198.65` |
| `computed_figures.charges_total` (4) | narration_table | `522.52` | `284.96` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `42` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `42` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `50` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `64038019.61` | `68120077.21` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `295427.81` | `232487.22` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `176841.22` | `403720.82` |
| `analysis.lowest_line_value` (3) | ledger_long | `239.29` | `99.39` |
| `analysis.lowest_line_value` (3) | modern | `39.91` | `139` |
| `analysis.lowest_line_value` (3) | classic_gst | `774.34` | `387.17` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `11` | `10` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `8` | `7` |
| `analysis.lines_10k_or_more` (3) | modern | `4` | `5` |
| `analysis.tax_on_18_percent_lines` (3) | ledger_long | `827465.6` | `817465.6` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4431.31` | `24618.4` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4619.99` | `25666.6` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `535575.1` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `649003.02` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `410020.5` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `202320.5` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `320500.2` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `155620.5` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `66082.08` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `103156.37` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `1075050.2` |
| `computed_figures.date_of_largest_debit` (3) | debit_credit_cols | `"2026-09-19"` | `"2026-09-02"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-10"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-24"` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1261533.68` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1295443.04` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `478275.1` |
| `computed_figures.debits_in_first_month` (3) | debit_credit_cols | `523180.18` | `1005650.18` |
| `computed_figures.debits_in_first_month` (3) | narration_table | `1531928.39` | `339997.81` |
| `computed_figures.debits_in_first_month` (3) | narration_table | `579727.62` | `82172.36` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `573054.1` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `1275007.47` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `1254158.61` |
| `computed_figures.minimum_balance` (3) | debit_credit_cols | `147146.3` | `454007.86` |
| `computed_figures.minimum_balance` (3) | narration_table | `1463.98` | `10971.88` |
| `computed_figures.minimum_balance` (3) | narration_table | `231875.15` | `770.82` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `127505.1` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `167520.12` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `200005.5` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `301020.2` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `130000.1` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `292050.2` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `200520.1` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `205025.1` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `310250.2` |
