# Report for run `r007b_tlca_grpo_9b`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8782,
      "value_token_f1": 0.8865,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.0641,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 3.56,
        "mean_s": 0.119,
        "single_req_s": 0.615,
        "mean_out_tok": 110.7,
        "max_out_tok": 141,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.4211,
      "value_token_f1": 0.5104,
      "schema_compliance": 0.9,
      "hier_path_recall": 0.8238,
      "path_set_f1": 0.8461,
      "type_precision": 0.8952,
      "strict_json_em": 0.0667,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 20.29,
        "mean_s": 0.676,
        "single_req_s": 0.545,
        "mean_out_tok": 200.9,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.6669,
      "value_token_f1": 0.7018,
      "schema_compliance": 1.0,
      "hier_path_recall": 0.9894,
      "path_set_f1": 0.983,
      "type_precision": 0.9096,
      "strict_json_em": 0.0846,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 12.2,
        "mean_s": 0.174,
        "single_req_s": 0.782,
        "mean_out_tok": 157.2,
        "max_out_tok": 208,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.6579,
    "value_token_f1": 0.6979,
    "schema_compliance": 0.983,
    "hier_path_recall": 0.9629,
    "path_set_f1": 0.9624,
    "type_precision": 0.9092
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8579,
    "value_token_f1": 0.8693,
    "schema_compliance": 0.9975,
    "hier_path_recall": 0.9952,
    "path_set_f1": 0.9955,
    "type_precision": 0.9218
  },
  "value_accuracy_unweighted_mean": 0.6554
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8782**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.56, 'mean_s': 0.119, 'single_req_s': 0.615, 'mean_out_tok': 110.7, 'max_out_tok': 141, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `117426.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `5000000.12` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `96300.58` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `20000.14` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `156000.15` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `520000.12` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `1960000.12` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `18400.57` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1600000.12` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `6407.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1395000.12` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76490000.5` |
| `analysis.discount_won` (2) | order_thread | `82.9` | `82.8` |
| `analysis.discount_won` (2) | order_thread | `289.8` | `289.71` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `10000.12` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `254500.58` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2046000.22` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1003000.52` |
| `computed_figures_total_final_quantity` (2) | order_thread | `267` | `265` |
| `computed_figures_total_final_quantity` (2) | order_thread | `152` | `192` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `50270.4` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `800000.13` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `140200.55` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `641000.12` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `3870000.46` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5400000.12` |
| `analysis.changedItemCount` (1) | order_thread | `2` | `3` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `731.3` | `731.1` |
| `analysis.most_expensive_item` (1) | order_thread | `"Copper Armoured Cable 3.5C x 25 sqmm XLPE"` | `"White Cement Based Wall Putty 40kg"` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `5009.04` |
| `analysisTotalUnits` (1) | order_thread | `539` | `449` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `303070.18` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `30000.14` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `122000.5` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `50` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.4211**
- schema compliance: 0.9  |  not JSON: 1  |  schema failures: 2
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 20.29, 'mean_s': 0.676, 'single_req_s': 0.545, 'mean_out_tok': 200.9, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Having four different buttons to turn on the TV and multime` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"A device to help find the remote and spatial division of bu` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"Whether the remote should include video recorder functions ` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"dislike"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"suggestion"` | `"question"` |
| `design_feedback[].feedback_items[].type` (21) | ami | `"question"` | `"<MISSING>"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"complex"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"not user friendly"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"Lithium battery"` | `"lithium battery"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"plastic case with special color"` |
| `key_discussion_points[]` (8) | ami | `"Need for neat features to justify the price"` | `"Remote controls are usually basic and come with TVs"` |
| `key_discussion_points[]` (8) | ami | `"Consideration of color options beyond basic grey or black"` | `"Need to make the remote control trendy and attractive"` |
| `key_discussion_points[]` (8) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"Consider color and design to differentiate from standard gr` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"Make the buttons easy to press and accessible."` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"Include a combined system for TV, DVD, etc. to reduce the n` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"Develop a remote that moves around the room to find the use` |
| `design_suggestions[].discussion_status` (7) | ami | `"agreed"` | `"discussed"` |
| `design_suggestions[].discussion_status` (7) | ami | `"agreed"` | `"future idea"` |
| `design_suggestions[].discussion_status` (7) | ami | `"discussed, then clarified to be TV only for now"` | `"discussed"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"fashionable design"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"corporate identity clear"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"user-friendly buttons"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition location finder"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"Hand dynamo for energy generation"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"Pink titanium material"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"basic TV functions"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"programmable buttons"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"locating device"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"interchangeable fascias"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Alastair"` | `"Louisa"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Nick"` | `"Robin"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Louisa"` | `"Robin"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"discuss technical points in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"collect information about how to gather data from programme` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"<MISSING>"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"feel good"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT display"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"all yellow design"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"No more use of teletext function, focus on internet instead` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"Remote control will only be used for television, not for ot` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The remote control must have a recognizable image of the so` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled for creativity by the company in restricting us onl` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"no whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"digital pens were cool"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"laptops were wireless and handy"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"shared network for putting everything"` |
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
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"50% only use 10% of buttons"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"rubber grip and double curved design"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"LCD display with advanced chip"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"<MISSING>"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case material"` | `"case material and shape"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case design"` | `"interface design"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"locator/homing feature"` | `"<MISSING>"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"plastic"` | `"plastic casing with single curve"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"single curve, solid unit"` | `"LCD display retained but with solid unit structure"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"removed"` | `"<MISSING>"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.6669**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 12.2, 'mean_s': 0.174, 'single_req_s': 0.782, 'mean_out_tok': 157.2, 'max_out_tok': 208, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_top_rate` (4) | ledger_long | `33390.38` | `32526.38` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `504606.88` | `500217.33` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `266228.48` | `2475296.27` |
| `analysis.count_large_lines` (4) | ledger_long | `8` | `5` |
| `analysis.count_large_lines` (4) | ledger_long | `7` | `6` |
| `analysis.count_large_lines` (4) | modern | `2` | `3` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `64038019.61` | `159969.14` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `295427.81` | `222150.72` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `176841.22` | `473623.67` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `955802.39` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `491090.04` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1349206.71` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `350050.15` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `420000.51` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `37` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `40` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `44` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `300000.12` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `470090.52` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `400200.12` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `156470.12` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `230000.51` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `87010.95` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `65952.08` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `72458.39` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `146536.07` |
| `computed_figures.date_of_largest_debit` (3) | debit_credit_cols | `"2026-09-19"` | `"2026-09-02"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-10"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-24"` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1244995.64` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1269498.02` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `590000.12` |
| `analysis.debits_5000_or_more` (3) | debit_credit_cols | `34` | `42` |
| `analysis.debits_5000_or_more` (3) | narration_table | `31` | `38` |
| `analysis.debits_5000_or_more` (3) | narration_table | `30` | `47` |
| `computed_figures.count_large_debits` (3) | debit_credit_cols | `40` | `42` |
| `computed_figures.count_large_debits` (3) | debit_credit_cols | `32` | `27` |
| `computed_figures.count_large_debits` (3) | narration_table | `40` | `50` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `170657.37` | `136930.33` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `141161.38` | `130354.38` |
| `computed_figures.total_atm_withdrawals` (3) | narration_table | `117977.2` | `138977.2` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `287753.38` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `500000.39` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `547560.27` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `153000.12` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `130000.52` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `131003.12` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `61303.47` | `43296.47` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `136522.5` | `110086.43` |
| `analysis.atm_withdrawal_total` (3) | narration_table | `170522.65` | `150724.33` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `279650.12` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `61000.55` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `171050.12` |
| `computed_figures.charges_total` (3) | debit_credit_cols | `463.96` | `464.05` |
| `computed_figures.charges_total` (3) | narration_table | `522.52` | `384.02` |
| `computed_figures.charges_total` (3) | narration_table | `439.48` | `342.43` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `143000.12` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `119050.52` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `191090.12` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `534273.49` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1055963.82` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `1176670.41` |
| `analysis.chargesTotal` (3) | debit_credit_cols | `308.08` | `298.01` |
| `analysis.chargesTotal` (3) | narration_table | `339.4` | `339.34` |
| `analysis.chargesTotal` (3) | narration_table | `480.38` | `428.67` |
| `delivery_address` (2) | ledger_long | `null` | `"<MISSING>"` |
| `delivery_address` (2) | classic_gst | `null` | `"<MISSING>"` |
| `analysis.discount_total` (2) | ledger_long | `1655988.64` | `13000.05` |
| `analysis.discount_total` (2) | classic_gst | `415.18` | `0` |
| `analysis.total_discount_given` (2) | ledger_long | `17640.42` | `10000` |
| `analysis.total_discount_given` (2) | classic_gst | `21.71` | `21.17` |
