# Report for run `r003_qwen35_9b_leaf3x_img`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.8923,
      "value_token_f1": 0.8936,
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
        "single_req_s": 0.631,
        "mean_out_tok": 110.8,
        "max_out_tok": 141,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.4103,
      "value_token_f1": 0.4775,
      "schema_compliance": 0.8667,
      "hier_path_recall": 0.7908,
      "path_set_f1": 0.813,
      "type_precision": 0.8571,
      "strict_json_em": 0.0333,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 20.76,
        "mean_s": 0.692,
        "single_req_s": 0.555,
        "mean_out_tok": 189.1,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.6166,
      "value_token_f1": 0.6549,
      "schema_compliance": 0.9701,
      "hier_path_recall": 0.9595,
      "path_set_f1": 0.954,
      "type_precision": 0.8875,
      "strict_json_em": 0.0547,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 12.41,
        "mean_s": 0.177,
        "single_req_s": 0.852,
        "mean_out_tok": 158.6,
        "max_out_tok": 209,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.6243,
    "value_token_f1": 0.6618,
    "schema_compliance": 0.9572,
    "hier_path_recall": 0.9371,
    "path_set_f1": 0.9372,
    "type_precision": 0.8879
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8686,
    "value_token_f1": 0.8731,
    "schema_compliance": 0.9954,
    "hier_path_recall": 0.9931,
    "path_set_f1": 0.9934,
    "type_precision": 0.92
  },
  "value_accuracy_unweighted_mean": 0.6397
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.8923**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.61, 'mean_s': 0.12, 'single_req_s': 0.631, 'mean_out_tok': 110.8, 'max_out_tok': 141, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `120000.25` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `5000000.12` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `96600.58` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `20000.14` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `150000.12` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `520000.11` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `1966000.12` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `20000.13` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `2000000.12` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `7407.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1400000.12` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76500000.11` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `10170.15` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `255600.18` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2046000.12` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1000000.12` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `50200.8` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `800000.12` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `130000.15` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `1000000.12` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `3890130.56` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5000000.12` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `731.3` | `731.1` |
| `analysis.most_expensive_item` (1) | order_thread | `"Copper Armoured Cable 3.5C x 25 sqmm XLPE"` | `"White Cement Based Wall Putty 40kg"` |
| `computedFigures.discountWon` (1) | order_thread | `5049.24` | `5009.04` |
| `analysis_total_units` (1) | order_thread | `623` | `723` |
| `analysisTotalUnits` (1) | order_thread | `539` | `439` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `320000.12` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `30000.12` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `130000.12` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `50` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.4103**
- schema compliance: 0.8667  |  not JSON: 2  |  schema failures: 2
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 20.76, 'mean_s': 0.692, 'single_req_s': 0.555, 'mean_out_tok': 189.1, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Having too many buttons on one remote"` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"Simple, easy to use remote with large buttons"` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (20) | ami | `"dislike"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (20) | ami | `"suggestion"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (20) | ami | `"question"` | `"<MISSING>"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"too many buttons"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"not user friendly"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"boring"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"Lithium battery"` | `"lithium battery"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"plastic case material"` |
| `key_discussion_points[]` (8) | ami | `"Need for neat features to justify the price"` | `"color and design differentiation from standard grey/black r` |
| `key_discussion_points[]` (8) | ami | `"Consideration of color options beyond basic grey or black"` | `"whistle feature for lost remotes"` |
| `key_discussion_points[]` (8) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"market competition and pricing analysis"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"fashionable design"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"corporate identity"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"user-friendly"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition location finder"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"Pink titanium material"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"Hand dynamo for energy generation"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"basic TV functions"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"programmable buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"speech recognition"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"voice recognition"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"interchangeable fascias"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"illumination for visibility in dark rooms"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"discuss the other aspects in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"collect information about the contents"` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"<MISSING>"` |
| `evaluationResults[].criterion` (5) | ami | `"Easy to use"` | `"easy to use"` |
| `evaluationResults[].criterion` (5) | ami | `"Fashionable"` | `"fashionable"` |
| `evaluationResults[].criterion` (5) | ami | `"Feel good (physically)"` | `"feel good"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT screen"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"whistle function"` |
| `primaryAccessibleFunctions[]` (5) | ami | `"volume controls"` | `"volume control"` |
| `primaryAccessibleFunctions[]` (5) | ami | `"play"` | `"play/stop functions"` |
| `primaryAccessibleFunctions[]` (5) | ami | `"back"` | `"<MISSING>"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"No more use of teletext function, focus on internet instead` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"Remote control will only be used for television, not for ot` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The remote control should have a recognizable image of the ` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"stifled by company restrictions to TV remote only"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"no whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"no internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"wireless laptops"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"dual microphones"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"digital pens"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Strong teamwork"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"On time"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Good communication"` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"organic shape"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"fashionable"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"ergonomic"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"numbered buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"categorized buttons"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"sliders"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% find current remotes ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% would pay more for a better-looking remote"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"50% only use 10% of buttons"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"to reduce cost and meet budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"to reduce cost while maintaining ergonomic functionality"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"<MISSING>"` |
| `technical_challenges[]` (4) | ami | `"Cost of including a lot of technology like speech recogniti` | `"how to gather information about the contents"` |
| `technical_challenges[]` (4) | ami | `"Compatibility of speech interface with a trendy, slim remot` | `"how to browse by contents"` |
| `technical_challenges[]` (4) | ami | `"Technical difficulty of browsing by content compared to bro` | `"<MISSING>"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"infrared transmission only (no receiver in remote)"` | `"infrared technology"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"cost-effectiveness"` | `"budget constraints"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"remote control should manage functions/menus internally (no` | `"compatibility with various TV models"` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Treble"` | `"bass"` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Bass"` | `"treble"` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Mono/Stereo"` | `"mono/stereo"` |
| `core_physical_buttons[]` (4) | ami | `"Power button"` | `"power button"` |
| `core_physical_buttons[]` (4) | ami | `"Channel selection (numbers)"` | `"channel volume selection"` |
| `core_physical_buttons[]` (4) | ami | `"Channel up/down"` | `"numbers"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.6166**
- schema compliance: 0.9701  |  not JSON: 1  |  schema failures: 1
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 12.41, 'mean_s': 0.177, 'single_req_s': 0.852, 'mean_out_tok': 158.6, 'max_out_tok': 209, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.count_large_lines` (6) | ledger_long | `8` | `4` |
| `analysis.count_large_lines` (6) | ledger_long | `8` | `7` |
| `analysis.count_large_lines` (6) | ledger_long | `7` | `5` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `33390.38` | `33126.12` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `504606.88` | `520016.93` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `266228.48` | `265005.27` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `64038019.61` | `69070.96` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `295427.81` | `222843.12` |
| `analysis.taxable_at_5_or_less` (4) | ledger_long | `176841.22` | `470272.72` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `979872.39` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `590000.11` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1418997.1` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `350000.11` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `1864753.26` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `420000.12` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `43` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `28` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `39` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `66364.19` | `56364.19` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `170657.37` | `131738.34` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `141161.38` | `130391.38` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `40` | `42` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `32` | `27` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `38` | `34` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `36` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `40` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `41` |
| `analysis.total_discount_given` (3) | ledger_long | `17640.42` | `100000.05` |
| `analysis.total_discount_given` (3) | ledger_long | `0` | `1000.03` |
| `analysis.total_discount_given` (3) | classic_gst | `21.71` | `25.41` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `263000.01` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `480000.12` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `400000.12` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `132400.12` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `160200.12` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `61000.97` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `65712.08` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `72458.39` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `296184.37` |
| `computed_figures.date_of_largest_debit` (3) | debit_credit_cols | `"2026-09-19"` | `"2026-09-04"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-10"` |
| `computed_figures.date_of_largest_debit` (3) | narration_table | `"2026-03-09"` | `"2026-03-24"` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1256105.66` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1282497.63` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `640000.11` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `339093.31` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `500000.05` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `554776.18` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `140000.51` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `100000.11` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `66000.01` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `61303.47` | `52296.87` |
| `analysis.atm_withdrawal_total` (3) | debit_credit_cols | `136522.5` | `110524.43` |
| `analysis.atm_withdrawal_total` (3) | narration_table | `170522.65` | `140760.35` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `200050.01` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `48036.46` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `110000.12` |
| `computed_figures.charges_total` (3) | debit_credit_cols | `463.96` | `413.96` |
| `computed_figures.charges_total` (3) | narration_table | `522.52` | `414.02` |
| `computed_figures.charges_total` (3) | narration_table | `439.48` | `302.42` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `113000.02` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `65000.12` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `100000.14` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `564273.59` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1094470.87` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `922558.39` |
| `delivery_address` (2) | ledger_long | `null` | `"<MISSING>"` |
| `delivery_address` (2) | classic_gst | `null` | `"<MISSING>"` |
| `analysis.discount_total` (2) | ledger_long | `1655988.64` | `1000000` |
| `analysis.discount_total` (2) | classic_gst | `415.18` | `0` |
| `analysis.lines_10k_or_more` (2) | ledger_long | `11` | `10` |
| `analysis.lines_10k_or_more` (2) | ledger_long | `8` | `7` |
