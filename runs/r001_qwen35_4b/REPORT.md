# Report for run `r001_qwen35_4b`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.7083,
      "value_token_f1": 0.706,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9385,
      "strict_json_em": 0.0,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 2.64,
        "mean_s": 0.088,
        "single_req_s": 0.583,
        "mean_out_tok": 158.7,
        "max_out_tok": 193,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.3852,
      "value_token_f1": 0.4685,
      "schema_compliance": 0.9333,
      "hier_path_recall": 0.895,
      "path_set_f1": 0.8855,
      "type_precision": 0.8953,
      "strict_json_em": 0.0,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 8.52,
        "mean_s": 0.284,
        "single_req_s": 0.566,
        "mean_out_tok": 271.7,
        "max_out_tok": 783,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.5078,
      "value_token_f1": 0.5433,
      "schema_compliance": 0.9851,
      "hier_path_recall": 0.9836,
      "path_set_f1": 0.9829,
      "type_precision": 0.903,
      "strict_json_em": 0.0149,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 8.61,
        "mean_s": 0.123,
        "single_req_s": 0.671,
        "mean_out_tok": 214.2,
        "max_out_tok": 276,
        "over_5s": 0
      }
    }
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.6918,
    "value_token_f1": 0.6932,
    "schema_compliance": 0.9977,
    "hier_path_recall": 0.9967,
    "path_set_f1": 0.9965,
    "type_precision": 0.9359
  },
  "value_accuracy_unweighted_mean": 0.5338
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.7083**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 2.64, 'mean_s': 0.088, 'single_req_s': 0.583, 'mean_out_tok': 158.7, 'max_out_tok': 193, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `116866.5` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `1085000.0` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `100963.78` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `10000.0` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `12566.5` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `10063.58` |
| `analysis.total_units` (4) | order_thread | `171` | `180.0` |
| `analysis.total_units` (4) | order_thread | `374` | `366` |
| `analysis.total_units` (4) | order_thread | `497` | `287` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `100698.54` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `10060.0` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `106565.69` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `3907.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `100000.0` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `1049999.89` |
| `analysis.discount_won` (3) | order_thread | `82.9` | `82.8` |
| `analysis.discount_won` (3) | order_thread | `3.12` | `2.52` |
| `analysis.discount_won` (3) | order_thread | `289.8` | `328.0` |
| `initial_delivery_date` (3) | order_thread | `null` | `"2026-08-18"` |
| `initial_delivery_date` (3) | order_thread | `null` | `"2026-08-04"` |
| `initial_delivery_date` (3) | order_thread | `null` | `"2026-04-20"` |
| `computed_figures_total_units` (3) | order_thread | `141` | `91` |
| `computed_figures_total_units` (3) | order_thread | `239` | `135` |
| `computed_figures_total_units` (3) | order_thread | `264` | `134` |
| `computed_figures_most_expensive_item` (3) | order_thread | `"Passenger Lift AMC 8 Passenger"` | `"FRLS Copper Wire 2.5 sqmm 90m Coil"` |
| `computed_figures_most_expensive_item` (3) | order_thread | `"Passenger Lift AMC 8 Passenger"` | `"Battery Operated Knapsack Sprayer 16L"` |
| `computed_figures_most_expensive_item` (3) | order_thread | `"Distribution Transformer 250kVA 11/0.433kV Oil Cooled"` | `"Line Interactive UPS 1kVA"` |
| `analysis.totalUnits` (2) | order_thread | `158` | `141` |
| `analysis.totalUnits` (2) | order_thread | `170` | `127` |
| `analysis.discountWon` (2) | order_thread | `46.22` | `12.6` |
| `analysis.discountWon` (2) | order_thread | `536.91` | `100.0` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `12450.0` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `2531.97` |
| `computed_figures_discount_won` (2) | order_thread | `23.2` | `3.6` |
| `computed_figures_discount_won` (2) | order_thread | `150` | `15.2` |
| `computedFigures.renegotiationSaving` (2) | order_thread | `123000` | `14600.0` |
| `computedFigures.renegotiationSaving` (2) | order_thread | `2728.5` | `2727.5` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `100000.0` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `100600.0` |
| `computed_figures_renegotiation_saving` (2) | order_thread | `731.3` | `455.65` |
| `computed_figures_renegotiation_saving` (2) | order_thread | `637.5` | `65.25` |
| `computed_figures_total_final_quantity` (2) | order_thread | `267` | `277` |
| `computed_figures_total_final_quantity` (2) | order_thread | `152` | `107` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `10000.0` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `1000000.0` |
| `cancelled_po_number` (2) | order_thread | `null` | `"PO/2026/7934"` |
| `cancelled_po_number` (2) | order_thread | `null` | `"PO/2026/419"` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `10554.4` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `100650.0` |
| `analysis_total_units` (2) | order_thread | `265` | `220` |
| `analysis_total_units` (2) | order_thread | `623` | `523` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `1000000.0` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `195563.14` |
| `computed_figures.total_units` (2) | order_thread | `262` | `272` |
| `computed_figures.total_units` (2) | order_thread | `126` | `146` |
| `computed_figures.renegotiation_saving` (2) | order_thread | `2738.4` | `276.8` |
| `computed_figures.renegotiation_saving` (2) | order_thread | `357.6` | `357.0` |
| `analysis.totalFinalQuantity` (2) | order_thread | `56` | `58` |
| `analysis.totalFinalQuantity` (2) | order_thread | `189` | `227` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.3852**
- schema compliance: 0.9333  |  not JSON: 0  |  schema failures: 2
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 8.52, 'mean_s': 0.284, 'single_req_s': 0.566, 'mean_out_tok': 271.7, 'max_out_tok': 783, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (23) | ami | `"Having four different buttons to press to actually turn on ` | `"Hates having four different buttons to turn on the TV (powe` |
| `design_feedback[].feedback_items[].description` (23) | ami | `"Multimedia overload from combining different remotes."` | `"Feels combining all remotes causes multimedia overload and ` |
| `design_feedback[].feedback_items[].description` (23) | ami | `"Include a device to help find lost remotes."` | `"Wants a device to help find the remote."` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"question"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"suggestion"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"suggestion"` | `"<MISSING>"` |
| `financialAssessment.keyComponents[]` (9) | ami | `"Lithium battery"` | `"battery"` |
| `financialAssessment.keyComponents[]` (9) | ami | `"voice sensor"` | `"electronics"` |
| `financialAssessment.keyComponents[]` (9) | ami | `"single curvature"` | `"case material"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"Too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"Complex design"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"Not user-friendly"` |
| `key_discussion_points[]` (8) | ami | `"Need for neat features to justify the price"` | `"Remote controls are typically grey or black and basic"` |
| `key_discussion_points[]` (8) | ami | `"Consideration of color options beyond basic grey or black"` | `"Need to make the remote trendy and attractive"` |
| `key_discussion_points[]` (8) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"Consider adding gimmicks like a whistle to prevent losing"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"Make buttons easy to press and accessible"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"Ensure the device is robust and won't get damaged easily"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"Make the device easy to use and see"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Nick"` | `"SPEAKER_02"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Alastair"` | `"SPEAKER_02"` |
| `design_suggestions[].speaker_name` (8) | ami | `"Nick"` | `"SPEAKER_02"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"switching channels"` | `"Switching channels"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"volume controls"` | `"Volume control"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"teletext"` | `"Teletext"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"User-friendly design"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"Fashionable appearance"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"Compromise between functionality and fashion"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"Location finding"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"New materials"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"Speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"Programmable buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"Basic TV functions"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"Simple to use and easy to learn"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"Comfortable to hold to reduce repetitive strain injury"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"Voice recognition for ease of use"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Assign roles and discuss design aspects in the next meeting` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"Collect information on how to gather data from programs or ` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"Use the whiteboard for discussion"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"Teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"LCD/Flat screen interface"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"Too many buttons"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, then clarified to be TV only for now"` | `"discussed"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, acknowledged as potentially conflicting with mul` | `"future idea"` |
| `design_suggestions[].discussion_status` (5) | ami | `"future idea"` | `"discussed"` |
| `target_characteristics[]` (5) | ami | `"marketable product"` | `"User-friendly for people who have difficulty seeing numbers` |
| `target_characteristics[]` (5) | ami | `"trendy"` | `"Ergonomic design"` |
| `target_characteristics[]` (5) | ami | `"completely new style"` | `"Trendy and original style"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"Do not use Teletext anymore; use Internet instead."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"The remote control will only be used for television, not fo` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The product image must be recognizable, such as using the c` |
| `delivery_date` (4) | order_call | `"2026-03-06"` | `"2026-02-28"` |
| `delivery_date` (4) | order_call | `"2026-10-25"` | `"2026-10-21"` |
| `delivery_date` (4) | order_call | `"2026-06-18"` | `null` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"Stifled by the company for restricting the project to a TV ` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"Lack of a whiteboard and no internet access"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"<MISSING>"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"Digital pens were fun and awesome"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"Laptops were handy and wireless"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"Shared network allowed putting everything on laptops"` |
| `evaluationResults[].criterion` (4) | ami | `"Easy to use"` | `"Easy to Use"` |
| `evaluationResults[].criterion` (4) | ami | `"Feel good (physically)"` | `"Feels Good"` |
| `evaluationResults[].criterion` (4) | ami | `"Technologically innovative"` | `"Technologically Innovative"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Strong teamwork"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"Listening to everyone"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Creativity"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"Simple design with few buttons"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"Organic shape"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"Hand-held and portable"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"Numbered buttons (9+1)"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"Keyboard"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"Hierarchical structure with category buttons (e.g., Movies,` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of people find their remote controls ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% of people would spend more money on a remote that looks` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"50% of users only use 10% of the buttons"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.5078**
- schema compliance: 0.9851  |  not JSON: 0  |  schema failures: 1
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 8.61, 'mean_s': 0.123, 'single_req_s': 0.671, 'mean_out_tok': 214.2, 'max_out_tok': 276, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_top_rate` (8) | ledger_long | `33390.38` | `63911376.75` |
| `analysis.taxable_at_top_rate` (8) | ledger_long | `504606.88` | `96019.44` |
| `analysis.taxable_at_top_rate` (8) | ledger_long | `266228.48` | `4971827.95` |
| `analysis.count_large_lines` (5) | ledger_long | `8` | `4` |
| `analysis.count_large_lines` (5) | ledger_long | `8` | `3` |
| `analysis.count_large_lines` (5) | ledger_long | `7` | `3` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `64038019.61` | `111443.0` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `295427.81` | `660568.26` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `176841.22` | `1117956.33` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `12` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `10` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `14` |
| `analysis.lowest_balance_date` (5) | debit_credit_cols | `"2026-02-06"` | `"2026-03-24"` |
| `analysis.lowest_balance_date` (5) | debit_credit_cols | `"2026-05-09"` | `"2026-05-13"` |
| `analysis.lowest_balance_date` (5) | debit_credit_cols | `"2026-03-21"` | `"2026-03-09"` |
| `computedFigures.lowRateTaxableTotal` (4) | ledger_long | `73787701.63` | `74805877.91` |
| `computedFigures.lowRateTaxableTotal` (4) | classic_gst | `1440920.02` | `337997.1` |
| `computedFigures.lowRateTaxableTotal` (4) | classic_gst | `0` | `45990.97` |
| `computed_figures.credits_in_second_month` (4) | debit_credit_cols | `0` | `1355328.34` |
| `computed_figures.credits_in_second_month` (4) | debit_credit_cols | `395701.08` | `100000.0` |
| `computed_figures.credits_in_second_month` (4) | debit_credit_cols | `589336.77` | `1000000.0` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `976116.17` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `650600.0` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1474740.75` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `1387005.78` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `271763.72` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `14` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `10` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `10` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `66364.19` | `100500.0` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `170657.37` | `168545.69` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `141161.38` | `105663.14` |
| `analysis.atm_withdrawal_total` (4) | debit_credit_cols | `61303.47` | `17257.0` |
| `analysis.atm_withdrawal_total` (4) | debit_credit_cols | `136522.5` | `105354.2` |
| `analysis.atm_withdrawal_total` (4) | narration_table | `170522.65` | `168567.13` |
| `computed_figures.charges_total` (4) | debit_credit_cols | `463.96` | `440.93` |
| `computed_figures.charges_total` (4) | narration_table | `200.65` | `300.04` |
| `computed_figures.charges_total` (4) | narration_table | `522.52` | `470.29` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `10` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `10` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `12` |
| `analysis_lines_taxed_5_or_less` (3) | ledger_long | `6` | `5` |
| `analysis_lines_taxed_5_or_less` (3) | ledger_long | `6` | `7` |
| `analysis_lines_taxed_5_or_less` (3) | classic_gst | `0` | `4` |
| `analysis.lines_taxed_5_or_less` (3) | ledger_long | `6` | `7` |
| `analysis.lines_taxed_5_or_less` (3) | ledger_long | `4` | `10` |
| `analysis.lines_taxed_5_or_less` (3) | ledger_long | `6` | `8` |
| `analysis.lowest_line_value` (3) | ledger_long | `239.29` | `20.99` |
| `analysis.lowest_line_value` (3) | modern | `1374.1` | `36` |
| `analysis.lowest_line_value` (3) | modern | `39.91` | `139.0` |
| `analysis.low_rate_line_count` (3) | ledger_long | `8` | `10` |
| `analysis.low_rate_line_count` (3) | modern | `1` | `2` |
| `analysis.low_rate_line_count` (3) | classic_gst | `2` | `4` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `11` | `4` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `8` | `6` |
| `analysis.lines_10k_or_more` (3) | modern | `4` | `1` |
| `analysis.tax_on_18_percent_lines` (3) | ledger_long | `827465.6` | `13066.6` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4431.31` | `24618.4` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4619.99` | `25596.6` |
| `computed_figures.lines_taxed_5_or_less` (3) | ledger_long | `4` | `6` |
| `computed_figures.lines_taxed_5_or_less` (3) | modern | `2` | `3` |
| `computed_figures.lines_taxed_5_or_less` (3) | classic_gst | `1` | `2` |
| `analysis.number_of_lines` (3) | ledger_long | `14` | `12` |
| `analysis.number_of_lines` (3) | modern | `10` | `9` |
| `analysis.number_of_lines` (3) | modern | `11` | `10` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `10365.94` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `109870.49` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `106536.45` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `108456.34` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `104466.47` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `108418.45` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `10556.66` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `106533.63` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `108407.38` |
