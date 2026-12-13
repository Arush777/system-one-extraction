# Report for run `r007c_r7_wise10`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8782,
      "value_token_f1": 0.8833,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.0641,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 3.65,
        "mean_s": 0.122,
        "single_req_s": 0.634,
        "mean_out_tok": 110.7,
        "max_out_tok": 141,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.415,
      "value_token_f1": 0.5123,
      "schema_compliance": 0.9,
      "hier_path_recall": 0.8333,
      "path_set_f1": 0.8489,
      "type_precision": 0.8952,
      "strict_json_em": 0.0667,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 21.07,
        "mean_s": 0.702,
        "single_req_s": 0.556,
        "mean_out_tok": 262.5,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.6663,
      "value_token_f1": 0.6995,
      "schema_compliance": 1.0,
      "hier_path_recall": 0.9894,
      "path_set_f1": 0.983,
      "type_precision": 0.9075,
      "strict_json_em": 0.0846,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 12.69,
        "mean_s": 0.181,
        "single_req_s": 0.813,
        "mean_out_tok": 159.6,
        "max_out_tok": 254,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.6565,
    "value_token_f1": 0.6962,
    "schema_compliance": 0.983,
    "hier_path_recall": 0.9645,
    "path_set_f1": 0.9629,
    "type_precision": 0.9078
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8577,
    "value_token_f1": 0.8663,
    "schema_compliance": 0.9975,
    "hier_path_recall": 0.9955,
    "path_set_f1": 0.9956,
    "type_precision": 0.9217
  },
  "value_accuracy_unweighted_mean": 0.6532
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8782**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.65, 'mean_s': 0.122, 'single_req_s': 0.634, 'mean_out_tok': 110.7, 'max_out_tok': 141, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `117426.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `10000000.5` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `96200.58` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `20000.02` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `156000.15` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `510000.12` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `1960000.12` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `20000.57` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1530000.12` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `6407.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1400000.12` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76490000.5` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `10170.12` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `254400.58` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2050000.12` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1003000.52` |
| `computed_figures_total_final_quantity` (2) | order_thread | `267` | `265` |
| `computed_figures_total_final_quantity` (2) | order_thread | `152` | `192` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `50270.4` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `800000.13` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `122000.5` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `640000.12` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `3870130.8` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5400000.12` |
| `analysis.changedItemCount` (1) | order_thread | `2` | `3` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `731.3` | `731.1` |
| `analysis.discount_won` (1) | order_thread | `289.8` | `289.77` |
| `analysis.most_expensive_item` (1) | order_thread | `"Copper Armoured Cable 3.5C x 25 sqmm XLPE"` | `"White Cement Based Wall Putty 40kg"` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `4992.84` |
| `computed_figures.total_units` (1) | order_thread | `262` | `362` |
| `analysisTotalUnits` (1) | order_thread | `539` | `449` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `300000.12` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `30000.14` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `120000.16` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `50` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.415**
- schema compliance: 0.9  |  not JSON: 2  |  schema failures: 1
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 21.07, 'mean_s': 0.702, 'single_req_s': 0.556, 'mean_out_tok': 262.5, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Having four different buttons to turn on the TV and multime` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"A device to help find the remote and spatial division of bu` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"Whether the remote should include video recorder functions ` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"dislike"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"suggestion"` | `"question"` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"question"` | `"<MISSING>"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"not user friendly"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"boring"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"Lithium battery"` | `"lithium battery"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"plastic case with special color"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"Make the buttons easy to press and accessible."` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"Consider a combined remote for TV, DVD, and other systems t` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"Develop a remote that moves around the room or a mini-lapto` |
| `design_suggestions[].speaker_name` (7) | ami | `"Alastair"` | `"Louisa"` |
| `design_suggestions[].speaker_name` (7) | ami | `"Nick"` | `"Robin"` |
| `design_suggestions[].speaker_name` (7) | ami | `"Louisa"` | `"Nick"` |
| `design_suggestions[].discussion_status` (7) | ami | `"agreed"` | `"discussed"` |
| `design_suggestions[].discussion_status` (7) | ami | `"agreed"` | `"future idea"` |
| `design_suggestions[].discussion_status` (7) | ami | `"discussed, then clarified to be TV only for now"` | `"discussed"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"fashionable design"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"corporate identity clear"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"user-friendly buttons"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"Location finder"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"Hand dynamo for energy generation"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"basic TV functions"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"programmable buttons"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"locating device"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"interchangeable fascias"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Discuss technical points in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"Collect information about how to gather data from programs ` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"Draw a conceptual design on the whiteboard"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"feel good"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT screen"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"all yellow design"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"No more use of teletext, focus on internet instead."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"The remote control will only be used for television, not fo` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The image of the society must be recognizable in the produc` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled by company restrictions to TV remote only"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"no whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"digital pens"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"wireless laptops"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"shared network"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Strong teamwork"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"On time"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Good communication"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"organic shape"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"fashionable and trendy"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"ergonomic"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"numbered buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"categorized buttons with hierarchical structure"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"sliders/rollers"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% find current remotes ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% would spend more on a better-looking remote"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"75% zap a lot (use remote frequently)"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"double curved with articulation"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"rubber grip"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"remote locator"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case material"` | `"case design"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case design"` | `"grip material"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"locator/homing feature"` | `"locator device"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"budget constraints"` |
| `technical_challenges[]` (4) | ami | `"Cost of including a lot of technology like speech recogniti` | `"Gathering information about program contents"` |
| `technical_challenges[]` (4) | ami | `"Compatibility of speech interface with a trendy, slim remot` | `"Browsing by content is trickier than by channel"` |
| `technical_challenges[]` (4) | ami | `"Technical difficulty of browsing by content compared to bro` | `"Fitting a speech recognition system into a slim remote cont` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.6663**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 12.69, 'mean_s': 0.181, 'single_req_s': 0.813, 'mean_out_tok': 159.6, 'max_out_tok': 254, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `64038019.61` | `153969.14` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `295427.81` | `222151.12` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `176841.22` | `473423.12` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `42` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `24` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `37` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `33390.38` | `32525.78` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `504606.88` | `500417.39` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `266228.48` | `2474006.27` |
| `analysis.count_large_lines` (4) | ledger_long | `8` | `5` |
| `analysis.count_large_lines` (4) | ledger_long | `7` | `6` |
| `analysis.count_large_lines` (4) | modern | `2` | `3` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `946822.39` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `493099.94` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1313156.7` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `370000.11` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `420000.11` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `42` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `26` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `35` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `66364.19` | `66364.29` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `170657.37` | `136930.31` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `141161.38` | `130354.38` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `36` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `37` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `40` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `330000.12` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `540000.12` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `409000.11` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `165450.12` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `266050.52` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `100000.52` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `65952.08` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `73458.39` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `156546.07` |
| `computed_figures.date_of_largest_debit` (3) | debit_credit_cols | `"2026-09-19"` | `"2026-09-02"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-10"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-24"` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1237995.77` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1262248.03` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `600200.12` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `337723.38` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `509611.69` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `542520.22` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `160250.11` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `142000.11` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `140030.12` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `61303.47` | `43296.47` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `136522.5` | `110086.47` |
| `analysis.atm_withdrawal_total` (3) | narration_table | `170522.65` | `150324.33` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `292050.01` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `61010.05` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `171050.12` |
| `computed_figures.charges_total` (3) | debit_credit_cols | `463.96` | `464.05` |
| `computed_figures.charges_total` (3) | narration_table | `522.52` | `384.02` |
| `computed_figures.charges_total` (3) | narration_table | `439.48` | `362.42` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `145020.12` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `130000.52` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `200000.12` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `532253.49` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1055813.79` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `1112580.91` |
| `delivery_address` (2) | ledger_long | `null` | `"<MISSING>"` |
| `delivery_address` (2) | classic_gst | `null` | `"<MISSING>"` |
| `analysis.discount_total` (2) | ledger_long | `1655988.64` | `0` |
| `analysis.discount_total` (2) | classic_gst | `415.18` | `0` |
| `analysis.total_discount_given` (2) | ledger_long | `17640.42` | `234903.2` |
| `analysis.total_discount_given` (2) | classic_gst | `21.71` | `21.17` |
| `analysis.lines_10k_or_more` (2) | ledger_long | `11` | `10` |
| `analysis.lines_10k_or_more` (2) | ledger_long | `8` | `7` |
