# Report for run `r001_qwen35_9b`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.7263,
      "value_token_f1": 0.7323,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9333,
      "strict_json_em": 0.0,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 4.01,
        "mean_s": 0.134,
        "single_req_s": 0.916,
        "mean_out_tok": 157.9,
        "max_out_tok": 194,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.404,
      "value_token_f1": 0.489,
      "schema_compliance": 0.9333,
      "hier_path_recall": 0.8987,
      "path_set_f1": 0.8831,
      "type_precision": 0.9118,
      "strict_json_em": 0.0,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 13.36,
        "mean_s": 0.445,
        "single_req_s": 0.832,
        "mean_out_tok": 286.1,
        "max_out_tok": 862,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.5335,
      "value_token_f1": 0.5571,
      "schema_compliance": 0.9552,
      "hier_path_recall": 0.9537,
      "path_set_f1": 0.9531,
      "type_precision": 0.8791,
      "strict_json_em": 0.0149,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 13.22,
        "mean_s": 0.189,
        "single_req_s": 1.05,
        "mean_out_tok": 214.2,
        "max_out_tok": 284,
        "over_5s": 0
      }
    }
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.7101,
    "value_token_f1": 0.7188,
    "schema_compliance": 0.9964,
    "hier_path_recall": 0.9955,
    "path_set_f1": 0.9951,
    "type_precision": 0.9304
  },
  "value_accuracy_unweighted_mean": 0.5546
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.7263**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 4.01, 'mean_s': 0.134, 'single_req_s': 0.916, 'mean_out_tok': 157.9, 'max_out_tok': 194, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `122366.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `2486995.5` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `107937.58` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `10065.58` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `106666.65` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `202650.0` |
| `analysis.total_units` (4) | order_thread | `171` | `176` |
| `analysis.total_units` (4) | order_thread | `374` | `377` |
| `analysis.total_units` (4) | order_thread | `497` | `675` |
| `computed_figures.total_units` (3) | order_thread | `79` | `81` |
| `computed_figures.total_units` (3) | order_thread | `262` | `372` |
| `computed_figures.total_units` (3) | order_thread | `126` | `124` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `106650.54` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `20000.97` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1503481.0` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `10000.0` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `106666.65` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `1066587.59` |
| `initial_delivery_date` (3) | order_thread | `null` | `"2026-08-18"` |
| `initial_delivery_date` (3) | order_thread | `null` | `"2026-08-04"` |
| `initial_delivery_date` (3) | order_thread | `null` | `"2026-04-20"` |
| `computed_figures_total_units` (3) | order_thread | `141` | `116` |
| `computed_figures_total_units` (3) | order_thread | `239` | `137` |
| `computed_figures_total_units` (3) | order_thread | `264` | `169` |
| `computed_figures_renegotiation_saving` (3) | order_thread | `731.3` | `713.08` |
| `computed_figures_renegotiation_saving` (3) | order_thread | `637.5` | `638.5` |
| `computed_figures_renegotiation_saving` (3) | order_thread | `0` | `106.48` |
| `computed_figures_total_final_quantity` (3) | order_thread | `267` | `342` |
| `computed_figures_total_final_quantity` (3) | order_thread | `391` | `791` |
| `computed_figures_total_final_quantity` (3) | order_thread | `152` | `142` |
| `analysis.totalUnits` (2) | order_thread | `158` | `166` |
| `analysis.totalUnits` (2) | order_thread | `170` | `122` |
| `analysis.discountWon` (2) | order_thread | `46.22` | `12.66` |
| `analysis.discountWon` (2) | order_thread | `536.91` | `487.7` |
| `analysis.discount_won` (2) | order_thread | `82.9` | `82.86` |
| `analysis.discount_won` (2) | order_thread | `289.8` | `322` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `24688.71` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `101279.58` |
| `computedFigures.renegotiationSaving` (2) | order_thread | `123000` | `120000.0` |
| `computedFigures.renegotiationSaving` (2) | order_thread | `2728.5` | `2727.0` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2002610` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1034156.8` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `50000` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `1000000.0` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `1006076.55` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `1066666.67` |
| `analysis_total_units` (2) | order_thread | `265` | `245` |
| `analysis_total_units` (2) | order_thread | `623` | `515` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `10000000` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `129000.0` |
| `computed_figures.renegotiation_saving` (2) | order_thread | `2738.4` | `256.8` |
| `computed_figures.renegotiation_saving` (2) | order_thread | `357.6` | `357.0` |
| `analysis.totalFinalQuantity` (2) | order_thread | `56` | `66` |
| `analysis.totalFinalQuantity` (2) | order_thread | `189` | `117` |
| `analysis.total_final_quantity` (1) | order_thread | `60` | `54` |
| `computedFigures.leadTimeDays` (1) | order_thread | `30` | `19` |
| `computed_figures_cancelled_items_value` (1) | order_thread | `2709` | `541.8` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.404**
- schema compliance: 0.9333  |  not JSON: 0  |  schema failures: 2
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 13.36, 'mean_s': 0.445, 'single_req_s': 0.832, 'mean_out_tok': 286.1, 'max_out_tok': 862, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Hates when there are four different buttons to turn on the ` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"Dislikes combining all different remotes together due to mu` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"Wants a device to help find the remote."` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"suggestion"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"question"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"suggestion"` | `"<MISSING>"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"Lithium battery"` | `"lithium battery"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"single curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"plastic case with special color"` |
| `key_discussion_points[]` (8) | ami | `"Need for neat features to justify the price"` | `"The remote control needs to be trendy and have neat feature` |
| `key_discussion_points[]` (8) | ami | `"Consideration of color options beyond basic grey or black"` | `"The selling price is set at 25 euros (approximately 15 poun` |
| `key_discussion_points[]` (8) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"Design considerations include color (moving away from stand` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"Make buttons easy to press as they were too small and hard ` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"The device should be robust and not get damaged easily."` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"The device should be easy to use with accessible buttons."` |
| `currentRemoteControlCriticisms[]` (8) | ami | `"A lot of buttons"` | `"Too many buttons"` |
| `currentRemoteControlCriticisms[]` (8) | ami | `"Always lose them"` | `"Users often lose the remote control"` |
| `currentRemoteControlCriticisms[]` (8) | ami | `"Complex"` | `"Too complex"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"switching channels"` | `"Switching channels"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"volume controls"` | `"Volume controls"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"teletext"` | `"Teletext"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"User-friendly design"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"Fashionable appearance"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"Corporate identity clear"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"Location finding"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"New materials"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"Speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"Limited number of buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"Programmability for favorite channels and volume settings"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"Less ugly design"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"Easy to use for new users"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"Comfortable to hold"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Discuss technical points in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"Collect information about gathering data from programs or c` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"Meet in five minutes to discuss other aspects"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"feel good"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"Teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT/LCD screen interface"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"Speech recognition (initially considered but rejected due t` |
| `target_characteristics[]` (5) | ami | `"marketable product"` | `"Trendy and completely new style"` |
| `target_characteristics[]` (5) | ami | `"trendy"` | `"User-friendly for people who can't see numbers well"` |
| `target_characteristics[]` (5) | ami | `"completely new style"` | `"Ergonomic design"` |
| `initial_design_discussions[].speaker_name` (5) | ami | `"Poppy"` | `"Tara"` |
| `initial_design_discussions[].speaker_name` (5) | ami | `"Tara"` | `"Genevieve"` |
| `initial_design_discussions[].speaker_name` (5) | ami | `"Genevieve"` | `"Tara"` |
| `initial_design_discussions[].speaker_role` (5) | ami | `"Industrial Designer"` | `"User Interface Designer"` |
| `initial_design_discussions[].speaker_role` (5) | ami | `"User Interface Designer"` | `"Marketing Expert"` |
| `initial_design_discussions[].speaker_role` (5) | ami | `"Marketing Expert"` | `"User Interface Designer"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"Do not use Teletext anymore; use Internet instead."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"The remote control will only be used for Television (not fo` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The image of the brand (Real Reaction) must be recognizable` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled for creativity by the company itself in restricting` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"didn't have a whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"digital pens were pretty cool"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"laptops for receiving everything were wireless and extremel` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"shared network where they could put all of the information"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Strong teamwork"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"Listened to everybody"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Met on time"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"Organic shape rather than boxy or computery"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"Simple design with few buttons"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"Handheld and portable"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"Numbered buttons (9+1 or 2)"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"Hierarchical structure with category buttons (e.g., Movie, ` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"Roller/slider mechanism for channels"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of people find their remote controls ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% of people would spend more money if the remote looked b` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"75% of users say they zap a lot (use remote regularly)"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"Rubber casing with double curved design and articulation"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"Advanced chip with LCD display and joystick"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"Special colored case (e.g., yellow/banana-like)"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.5335**
- schema compliance: 0.9552  |  not JSON: 0  |  schema failures: 3
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 13.22, 'mean_s': 0.189, 'single_req_s': 1.05, 'mean_out_tok': 214.2, 'max_out_tok': 284, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_top_rate` (8) | ledger_long | `33390.38` | `63911376.75` |
| `analysis.taxable_at_top_rate` (8) | ledger_long | `504606.88` | `1117956.33` |
| `analysis.taxable_at_top_rate` (8) | ledger_long | `266228.48` | `4237809.0` |
| `analysis.count_large_lines` (6) | ledger_long | `8` | `10` |
| `analysis.count_large_lines` (6) | ledger_long | `8` | `10` |
| `analysis.count_large_lines` (6) | modern | `2` | `4` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `64038019.61` | `100300.45` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `295427.81` | `234903.2` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `176841.22` | `1117956.33` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `28` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `10` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `103` |
| `analysis.lines_taxed_5_or_less` (4) | ledger_long | `6` | `5` |
| `analysis.lines_taxed_5_or_less` (4) | ledger_long | `4` | `5` |
| `analysis.lines_taxed_5_or_less` (4) | ledger_long | `6` | `7` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `103456.89` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `100000.0` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1474541.56` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `1387005.78` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `246666.56` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `0` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `12` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `19` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `66364.19` | `103233.19` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `170657.37` | `196656.54` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `141161.38` | `116500.63` |
| `analysis.atm_withdrawal_total` (4) | debit_credit_cols | `61303.47` | `36500.01` |
| `analysis.atm_withdrawal_total` (4) | debit_credit_cols | `136522.5` | `101400.0` |
| `analysis.atm_withdrawal_total` (4) | narration_table | `170522.65` | `146406.54` |
| `analysis.lowest_balance_date` (4) | debit_credit_cols | `"2026-02-06"` | `"2026-03-16"` |
| `analysis.lowest_balance_date` (4) | debit_credit_cols | `"2026-05-09"` | `"2026-05-08"` |
| `analysis.lowest_balance_date` (4) | narration_table | `"2026-07-06"` | `"2026-08-19"` |
| `computed_figures.charges_total` (4) | debit_credit_cols | `463.96` | `382.5` |
| `computed_figures.charges_total` (4) | narration_table | `200.65` | `280.65` |
| `computed_figures.charges_total` (4) | narration_table | `522.52` | `289.53` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `15` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `29` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `23` |
| `analysis.low_rate_line_count` (3) | ledger_long | `8` | `6` |
| `analysis.low_rate_line_count` (3) | modern | `1` | `2` |
| `analysis.low_rate_line_count` (3) | classic_gst | `2` | `3` |
| `analysis.tax_on_18_percent_lines` (3) | ledger_long | `827465.6` | `1290550.2` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4431.31` | `24618.4` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4619.99` | `25666.6` |
| `computedFigures.lowRateTaxableTotal` (3) | ledger_long | `73787701.63` | `13611.2` |
| `computedFigures.lowRateTaxableTotal` (3) | classic_gst | `1440920.02` | `1460395.3` |
| `computedFigures.lowRateTaxableTotal` (3) | classic_gst | `0` | `46010.97` |
| `analysis.lowest_line_value` (3) | modern | `1374.1` | `1726.56` |
| `analysis.lowest_line_value` (3) | modern | `39.91` | `139.0` |
| `analysis.lowest_line_value` (3) | classic_gst | `774.34` | `387.17` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `935876.4` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `826673.29` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `4606.0` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `103456.89` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `104665.66` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `1531928.39` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `48500.0` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `53854.55` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `108646.44` |
| `computed_figures.first_month_debit_total` (3) | debit_credit_cols | `1112272.51` | `103456.89` |
| `computed_figures.first_month_debit_total` (3) | debit_credit_cols | `163942.85` | `756225.25` |
| `computed_figures.first_month_debit_total` (3) | narration_table | `221259.66` | `1291404.92` |
| `computed_figures.date_of_largest_debit` (3) | debit_credit_cols | `"2026-09-19"` | `"2026-09-27"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-23"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-05"` |
| `computed_figures.biggest_credit_amount` (3) | debit_credit_cols | `242142.87` | `193843.5` |
| `computed_figures.biggest_credit_amount` (3) | narration_table | `282927.98` | `129379.46` |
| `computed_figures.biggest_credit_amount` (3) | narration_table | `293481.92` | `224279.07` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `0` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1318831.48` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `1864753.26` |
| `computed_figures.debits_in_first_month` (3) | debit_credit_cols | `523180.18` | `103233.19` |
| `computed_figures.debits_in_first_month` (3) | narration_table | `1531928.39` | `153192.81` |
| `computed_figures.debits_in_first_month` (3) | narration_table | `579727.62` | `104658.54` |
