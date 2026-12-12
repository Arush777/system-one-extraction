# Report for run `r004b_field_diff_rpo_4b`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8615,
      "value_token_f1": 0.8694,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.0641,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 2.27,
        "mean_s": 0.076,
        "single_req_s": 0.385,
        "mean_out_tok": 110.3,
        "max_out_tok": 140,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.3923,
      "value_token_f1": 0.4372,
      "schema_compliance": 0.8,
      "hier_path_recall": 0.7393,
      "path_set_f1": 0.7533,
      "type_precision": 0.7952,
      "strict_json_em": 0.0667,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 12.91,
        "mean_s": 0.43,
        "single_req_s": 0.345,
        "mean_out_tok": 194.7,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.5709,
      "value_token_f1": 0.5964,
      "schema_compliance": 0.9104,
      "hier_path_recall": 0.9091,
      "path_set_f1": 0.9075,
      "type_precision": 0.8446,
      "strict_json_em": 0.0299,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 7.78,
        "mean_s": 0.111,
        "single_req_s": 0.494,
        "mean_out_tok": 154.0,
        "max_out_tok": 204,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.5856,
    "value_token_f1": 0.6117,
    "schema_compliance": 0.9055,
    "hier_path_recall": 0.8944,
    "path_set_f1": 0.8957,
    "type_precision": 0.8484
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8375,
    "value_token_f1": 0.8471,
    "schema_compliance": 0.9912,
    "hier_path_recall": 0.9897,
    "path_set_f1": 0.99,
    "type_precision": 0.9166
  },
  "value_accuracy_unweighted_mean": 0.6082
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8615**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 2.27, 'mean_s': 0.076, 'single_req_s': 0.385, 'mean_out_tok': 110.3, 'max_out_tok': 140, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `118800.25` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `4600000.2` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `100000.8` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `17000.8` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `120000.8` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `420000.8` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `1960000.8` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `17800.81` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1700000.8` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `6200.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1420000.8` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76400000.8` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `10220.6` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `253800.63` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2066000.8` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `106000.8` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `70000.8` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `1000000.8` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `128000.6` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `1200000.2` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `3820000.8` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5006000.8` |
| `analysis.cancelledItemsValue` (1) | order_thread | `3916.4` | `0` |
| `original_delivery_date` (1) | order_thread | `"2026-08-28"` | `"Aug 28, 2026"` |
| `computed_figures_total_units` (1) | order_thread | `141` | `131` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `731.3` | `731.1` |
| `computed_figures_items_changed` (1) | order_thread | `1` | `2` |
| `analysis.changed_item_count` (1) | order_thread | `1` | `2` |
| `computed_figures_total_final_quantity` (1) | order_thread | `267` | `265` |
| `computed_figures_highest_priced_item` (1) | order_thread | `"Cuplock Scaffolding Rental per Set"` | `"Cuplock Scaffolding Rental per Set - 2 Month"` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `4978.84` |
| `analysis.total_units` (1) | order_thread | `497` | `457` |
| `computedFigures.itemsChanged` (1) | order_thread | `1` | `0` |
| `analysisTotalUnits` (1) | order_thread | `539` | `439` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `230000.8` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `30000.6` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `150000.8` |
| `analysis.totalUnits` (1) | order_thread | `170` | `165` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.3923**
- schema compliance: 0.8  |  not JSON: 2  |  schema failures: 4
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 12.91, 'mean_s': 0.43, 'single_req_s': 0.345, 'mean_out_tok': 194.7, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Having four different buttons to turn on the TV is annoying` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"I like it if the remote doesn't require moving around to wo` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"Maybe have one remote with main functions and another with ` |
| `design_feedback[].feedback_items[].type` (19) | ami | `"dislike"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (19) | ami | `"suggestion"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (19) | ami | `"suggestion"` | `"<MISSING>"` |
| `financialAssessment.keyComponents[]` (9) | ami | `"Lithium battery"` | `"battery"` |
| `financialAssessment.keyComponents[]` (9) | ami | `"voice sensor"` | `"electronics"` |
| `financialAssessment.keyComponents[]` (9) | ami | `"single curvature"` | `"case material"` |
| `key_discussion_points[]` (8) | ami | `"Need for neat features to justify the price"` | `"profit of fifty million euros"` |
| `key_discussion_points[]` (8) | ami | `"Consideration of color options beyond basic grey or black"` | `"twenty five euros"` |
| `key_discussion_points[]` (8) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"trendy"` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"Make the buttons easier to press and more accessible."` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"Ensure the device is robust and not easily damaged."` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"Include better instructions with the remote."` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Fancy"` | `"fanciness"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Technology"` | `"technology"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Robustness"` | `"robustness"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"user-friendly"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"fashionable"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"clear corporate identity"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"basic tv functions"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"programmable buttons"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"Voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"Fewer buttons"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"Easy to use"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"discuss the functional design in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"collect information about the content and channels"` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"draw a conceptual design on the whiteboard"` |
| `initial_design_discussions[].speaker_name` (6) | ami | `"Genevieve"` | `"Heather"` |
| `initial_design_discussions[].speaker_name` (6) | ami | `"Poppy"` | `"Tara"` |
| `initial_design_discussions[].speaker_name` (6) | ami | `"Tara"` | `"Genevieve"` |
| `initial_design_discussions[].speaker_role` (6) | ami | `"Marketing Expert"` | `"Project Manager"` |
| `initial_design_discussions[].speaker_role` (6) | ami | `"Industrial Designer"` | `"User Interface Designer"` |
| `initial_design_discussions[].speaker_role` (6) | ami | `"User Interface Designer"` | `"Marketing Expert"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"technologically innovative"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"tft screen"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"lcd screen"` |
| `design_suggestions[].speaker_name` (5) | ami | `"Louisa"` | `"Robin"` |
| `design_suggestions[].speaker_name` (5) | ami | `"Robin"` | `"Alastair"` |
| `design_suggestions[].speaker_name` (5) | ami | `"Robin"` | `"<MISSING>"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, then clarified to be TV only for now"` | `"future idea"` |
| `design_suggestions[].discussion_status` (5) | ami | `"discussed, acknowledged as potentially conflicting with mul` | `"agreed"` |
| `design_suggestions[].discussion_status` (5) | ami | `"future idea"` | `"<MISSING>"` |
| `primaryAccessibleFunctions[]` (5) | ami | `"volume controls"` | `"volume control"` |
| `primaryAccessibleFunctions[]` (5) | ami | `"play"` | `"<MISSING>"` |
| `primaryAccessibleFunctions[]` (5) | ami | `"back"` | `"<MISSING>"` |
| `target_characteristics[]` (5) | ami | `"marketable product"` | `"trendy"` |
| `target_characteristics[]` (5) | ami | `"trendy"` | `"original"` |
| `target_characteristics[]` (5) | ami | `"completely new style"` | `"user-friendly"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"Don't use teletext anymore."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"The remote control will only be used for television."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The remote control should be yellow."` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled by company restrictions"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"no whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"wireless laptops"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"shared network"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"dual microphones"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"team work"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"creativity"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"new ideas found"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"trendy"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"fashionable"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"simple"` |
| `design_feedback[].speaker_name` (4) | ami | `"Jessy"` | `"JESSY"` |
| `design_feedback[].speaker_name` (4) | ami | `"Iain"` | `"ALIMA"` |
| `design_feedback[].speaker_name` (4) | ami | `"Alima Buccianti"` | `"IAIN"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% find current remotes ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% would spend more on a better looking remote"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"50% only use 10% of buttons"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.5709**
- schema compliance: 0.9104  |  not JSON: 0  |  schema failures: 6
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 7.78, 'mean_s': 0.111, 'single_req_s': 0.494, 'mean_out_tok': 154.0, 'max_out_tok': 204, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_top_rate` (6) | ledger_long | `33390.38` | `33151.96` |
| `analysis.taxable_at_top_rate` (6) | ledger_long | `504606.88` | `400000.66` |
| `analysis.taxable_at_top_rate` (6) | ledger_long | `266228.48` | `210000.82` |
| `analysis.count_large_lines` (5) | ledger_long | `8` | `5` |
| `analysis.count_large_lines` (5) | ledger_long | `8` | `7` |
| `analysis.count_large_lines` (5) | ledger_long | `7` | `6` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `64038019.61` | `159771.53` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `295427.81` | `230004.87` |
| `analysis.taxable_at_5_or_less` (5) | ledger_long | `176841.22` | `380800.12` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `42` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `30` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `42` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `924271.63` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `606224.65` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1299206.92` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `380000.8` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1000000` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `500000.8` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `38` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `30` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `38` |
| `computed_figures.charges_total` (4) | debit_credit_cols | `463.96` | `369.96` |
| `computed_figures.charges_total` (4) | narration_table | `200.65` | `250.65` |
| `computed_figures.charges_total` (4) | narration_table | `522.52` | `406.32` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `38` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `32` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `42` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `11` | `8` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `8` | `6` |
| `analysis.lines_10k_or_more` (3) | modern | `4` | `3` |
| `computedFigures.lowRateTaxableTotal` (3) | ledger_long | `73787701.63` | `74000000.36` |
| `computedFigures.lowRateTaxableTotal` (3) | classic_gst | `1440920.02` | `1140920.02` |
| `computedFigures.lowRateTaxableTotal` (3) | classic_gst | `6214.48` | `6364.58` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `260000.3` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `500009.9` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `360033.53` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `188000.88` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `280000.3` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `100000.3` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `68835.34` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `72408.39` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `188799.88` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1186205.72` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1320497.52` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `700000` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `170657.37` | `127668.86` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `141161.38` | `127392.25` |
| `computed_figures.total_atm_withdrawals` (3) | narration_table | `117977.2` | `117977.11` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `280000.8` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `380000.8` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `280000.1` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `100200.62` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `100200.8` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `100000.2` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `61303.47` | `61297.47` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `136522.5` | `102484.47` |
| `analysis.atm_withdrawal_total` (3) | narration_table | `170522.65` | `138082.16` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `180000.8` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `70000.8` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `100000.2` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `109810.03` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `100000.2` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `170000.3` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `567463.58` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1065863.87` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `115258.23` |
| `analysis.chargesTotal` (3) | debit_credit_cols | `308.08` | `298.08` |
| `analysis.chargesTotal` (3) | narration_table | `339.4` | `309.34` |
| `analysis.chargesTotal` (3) | narration_table | `480.38` | `439.27` |
| `analysis.discount_total` (2) | ledger_long | `1655988.64` | `0` |
| `analysis.discount_total` (2) | classic_gst | `415.18` | `0` |
| `analysis.total_discount_given` (2) | ledger_long | `17640.42` | `0` |
| `analysis.total_discount_given` (2) | classic_gst | `21.71` | `0` |
