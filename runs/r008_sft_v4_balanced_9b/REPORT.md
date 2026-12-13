# Report for run `r008_sft_v4_balanced_9b`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8795,
      "value_token_f1": 0.8814,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.1026,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 3.59,
        "mean_s": 0.12,
        "single_req_s": 0.612,
        "mean_out_tok": 110.9,
        "max_out_tok": 141,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.4544,
      "value_token_f1": 0.5339,
      "schema_compliance": 0.8667,
      "hier_path_recall": 0.8072,
      "path_set_f1": 0.827,
      "type_precision": 0.8397,
      "strict_json_em": 0.0667,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 9.7,
        "mean_s": 0.323,
        "single_req_s": 0.551,
        "mean_out_tok": 153.2,
        "max_out_tok": 388,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.6158,
      "value_token_f1": 0.6469,
      "schema_compliance": 0.9403,
      "hier_path_recall": 0.9362,
      "path_set_f1": 0.9334,
      "type_precision": 0.8626,
      "strict_json_em": 0.0547,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 13.78,
        "mean_s": 0.197,
        "single_req_s": 0.824,
        "mean_out_tok": 164.5,
        "max_out_tok": 442,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.6293,
    "value_token_f1": 0.6641,
    "schema_compliance": 0.9371,
    "hier_path_recall": 0.9242,
    "path_set_f1": 0.9257,
    "type_precision": 0.8681
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8577,
    "value_token_f1": 0.8628,
    "schema_compliance": 0.9942,
    "hier_path_recall": 0.9925,
    "path_set_f1": 0.9929,
    "type_precision": 0.9185
  },
  "value_accuracy_unweighted_mean": 0.6499
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8795**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.59, 'mean_s': 0.12, 'single_req_s': 0.612, 'mean_out_tok': 110.9, 'max_out_tok': 141, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `120366.8` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `4500000.62` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `96600.58` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `20050.12` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `150000.12` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `590000.52` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `1960000.12` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `18400.53` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1600000.12` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `6900.5` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1400000.12` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76500000.12` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `10180.12` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `254220.58` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2050000.62` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1090000.52` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `58900.84` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `850000.12` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `129050.65` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `640000.12` |
| `analysis.total_units` (2) | order_thread | `374` | `364` |
| `analysis.total_units` (2) | order_thread | `497` | `457` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `4009234.6` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5000000.62` |
| `computed_figures_total_final_quantity` (1) | order_thread | `267` | `265` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `4989.24` |
| `analysis.renegotiation_saving` (1) | order_thread | `14.4` | `12` |
| `computed_figures.total_units` (1) | order_thread | `262` | `362` |
| `analysisTotalUnits` (1) | order_thread | `539` | `349` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `350050.12` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `31000.12` |
| `computed_figures.highest_priced_item` (1) | order_thread | `"On-Grid Solar Inverter 5kW Single Phase"` | `"Electrical Wiring Installation Work for Office Premises"` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `130050.12` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `50` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.4544**
- schema compliance: 0.8667  |  not JSON: 1  |  schema failures: 3
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 9.7, 'mean_s': 0.323, 'single_req_s': 0.551, 'mean_out_tok': 153.2, 'max_out_tok': 388, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"Too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"Complex"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"Not user friendly"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"Lithium battery"` | `"battery"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"plastic case material"` |
| `key_discussion_points[]` (8) | ami | `"Need for neat features to justify the price"` | `"Remote controls are usually basic and come with TVs"` |
| `key_discussion_points[]` (8) | ami | `"Consideration of color options beyond basic grey or black"` | `"Universal remote controls are the only ones people buy sepa` |
| `key_discussion_points[]` (8) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"Selling at 25 euros requires neat features"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"EASY TO PRESS BUTTONS"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"ROBUST AND WON'T GET DAMAGED TOO EASILY"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"EASY TO USE AND SEE"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Nick"` | `"SPEAKER_02"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Alastair"` | `"SPEAKER_02"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Nick"` | `"SPEAKER_02"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"switching channels"` | `"Switching channels"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"volume controls"` | `"Volume controls"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"teletext"` | `"Teletext"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"Fashionable design"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"Clear corporate identity"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"User-friendly buttons"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"Location finding"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"New materials"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"Basic TV functions (power, volume, channel)"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"Programmable buttons (favorite channels, volume settings)"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"<MISSING>"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"interchangeable fascias"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"illumination for visibility in dark rooms"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Discuss technical points in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"Collect information about content gathering"` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"<MISSING>"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"feel good"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"Teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT/LCD screen"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"Speech recognition (full system)"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, then clarified to be TV only for now"` | `"future idea"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, acknowledged as potentially conflicting with mul` | `"future idea"` |
| `design_suggestions[].discussion_status` (5) | ami | `"future idea"` | `"agreed"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"Product must be fashionable and attractive"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"<MISSING>"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"<MISSING>"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled for creativity by company restricting to TV remote ` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"no whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"digital pens were cool"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"laptops for receiving everything were wireless and handy"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"shared network for putting all information"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Team work is strong"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"Listened to everybody"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Met on time"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"Organic shape"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"Limited buttons"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"Trendy and fashionable"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"Numbered buttons (9+1)"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"Rolling/slider buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"Hierarchical category buttons (e.g., Movie, Documentary)"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of people find their remote controls ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% of people would spend more money on a remote that looks` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"75% of users say they zap a lot (use remote regularly)"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"Rubber casing with double curve and articulation"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"Locating device (remote finder)"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"USB connection"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case material"` | `"Casing material and design"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case design"` | `"Locating device"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"locator/homing feature"` | `"USB connection"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"plastic"` | `"Plastic casing with single curve design (articulation retai` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"single curve, solid unit"` | `"Removed from design"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"removed"` | `"Removed from design"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction to meet budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost constraints (estimated at 4 euros)"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost constraints"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.6158**
- schema compliance: 0.9403  |  not JSON: 1  |  schema failures: 3
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 13.78, 'mean_s': 0.197, 'single_req_s': 0.824, 'mean_out_tok': 164.5, 'max_out_tok': 442, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `35` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `25` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `32` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `33390.38` | `3334032.29` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `504606.88` | `470054.87` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `266228.48` | `247608.27` |
| `analysis.count_large_lines` (4) | ledger_long | `8` | `10` |
| `analysis.count_large_lines` (4) | ledger_long | `7` | `6` |
| `analysis.count_large_lines` (4) | modern | `2` | `3` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `64038019.61` | `64514179.62` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `295427.81` | `234903.2` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `176841.22` | `319223.66` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `962222.39` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `590000.02` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1379207.1` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `350050.01` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `390000.11` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `40` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `26` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `35` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `66364.19` | `56364.19` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `170657.37` | `137308.31` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `141161.38` | `130371.38` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `39` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `39` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `40` |
| `analysis.discount_total` (3) | ledger_long | `1655988.64` | `10000.05` |
| `analysis.discount_total` (3) | modern | `0` | `"<MISSING>"` |
| `analysis.discount_total` (3) | classic_gst | `415.18` | `100.08` |
| `analysis.total_discount_given` (3) | ledger_long | `17640.42` | `234903.2` |
| `analysis.total_discount_given` (3) | ledger_long | `0` | `1000.03` |
| `analysis.total_discount_given` (3) | classic_gst | `21.71` | `21.53` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `11` | `10` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `8` | `7` |
| `analysis.lines_10k_or_more` (3) | modern | `4` | `5` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `150050.12` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `200000.12` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `115000.92` |
| `computed_figures.date_of_largest_debit` (3) | debit_credit_cols | `"2026-09-19"` | `"2026-09-02"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-10"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-24"` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1246955.67` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1282497.63` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `550000.15` |
| `branch` (3) | debit_credit_cols | `"Warangal MG Road"` | `"STATE BANK OF INDIA"` |
| `branch` (3) | debit_credit_cols | `"Kanpur City Centre"` | `"KOTAK MAHINDRA BANK"` |
| `branch` (3) | debit_credit_cols | `"Faridabad MG Road"` | `"STATE BANK OF INDIA"` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `287030.41` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `507111.66` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `530000.22` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `140000.51` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `130050.11` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `140090.01` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `61303.47` | `61297.47` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `136522.5` | `110084.43` |
| `analysis.atm_withdrawal_total` (3) | narration_table | `170522.65` | `159822.65` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `190040.51` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `100000.87` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `150050.01` |
| `computed_figures.charges_total` (3) | debit_credit_cols | `463.96` | `410.46` |
| `computed_figures.charges_total` (3) | narration_table | `522.52` | `492.42` |
| `computed_figures.charges_total` (3) | narration_table | `439.48` | `390.36` |
| `computed_figures.minimum_balance` (3) | debit_credit_cols | `213823.08` | `16566.24` |
| `computed_figures.minimum_balance` (3) | narration_table | `1463.98` | `1097.18` |
| `computed_figures.minimum_balance` (3) | narration_table | `231875.15` | `1521.29` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `130040.12` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `155000.01` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `250050.51` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `547233.49` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1026463.42` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `890020.55` |
| `analysis.chargesTotal` (3) | debit_credit_cols | `308.08` | `278.08` |
| `analysis.chargesTotal` (3) | narration_table | `339.4` | `339.34` |
| `analysis.chargesTotal` (3) | narration_table | `480.38` | `429.37` |
