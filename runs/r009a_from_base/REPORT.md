# Report for run `r009a_from_base`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.9026,
      "value_token_f1": 0.9058,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.1026,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 3.56,
        "mean_s": 0.119,
        "single_req_s": 0.614,
        "mean_out_tok": 111,
        "max_out_tok": 141,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.6201,
      "value_token_f1": 0.7089,
      "schema_compliance": 0.9667,
      "hier_path_recall": 0.934,
      "path_set_f1": 0.9159,
      "type_precision": 0.9305,
      "strict_json_em": 0.2,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 10.33,
        "mean_s": 0.344,
        "single_req_s": 0.565,
        "mean_out_tok": 176.1,
        "max_out_tok": 475,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.7615,
      "value_token_f1": 0.7799,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9181,
      "strict_json_em": 0.1493,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 12.25,
        "mean_s": 0.175,
        "single_req_s": 0.793,
        "mean_out_tok": 154.5,
        "max_out_tok": 206,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.7594,
    "value_token_f1": 0.7874,
    "schema_compliance": 0.9943,
    "hier_path_recall": 0.9888,
    "path_set_f1": 0.9857,
    "type_precision": 0.921
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8896,
    "value_token_f1": 0.8956,
    "schema_compliance": 0.9992,
    "hier_path_recall": 0.9984,
    "path_set_f1": 0.9979,
    "type_precision": 0.9231
  },
  "value_accuracy_unweighted_mean": 0.7614
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.9026**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.56, 'mean_s': 0.119, 'single_req_s': 0.614, 'mean_out_tok': 111, 'max_out_tok': 141, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `119426.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `5000000.5` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `98000.58` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `17000.12` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `150000.12` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `500500.12` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `2000000.02` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `19000.57` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1700000.22` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `5407.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1410000.12` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76500000.05` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `15000.12` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `255000.57` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2050000.22` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1000000.57` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `58800.8` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `1000000.53` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `130000.8` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `600000.52` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `4000834.66` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5000000.62` |
| `computed_figures_total_units` (1) | order_thread | `239` | `139` |
| `computed_figures_renegotiation_saving` (1) | order_thread | `731.3` | `731.1` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `250000.52` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `40000.52` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `125000.52` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `49` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.6201**
- schema compliance: 0.9667  |  not JSON: 1  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 10.33, 'mean_s': 0.344, 'single_req_s': 0.565, 'mean_out_tok': 176.1, 'max_out_tok': 475, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Having four different buttons to press to turn on the TV (p` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"Multimedia overload from combining different remotes"` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"A device to help find lost remotes"` |
| `design_feedback[].feedback_items[].type` (14) | ami | `"question"` | `"suggestion"` |
| `design_feedback[].feedback_items[].type` (14) | ami | `"suggestion"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (14) | ami | `"suggestion"` | `"<MISSING>"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"voice sensor"` | `"Voice sensor"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"Single curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"Plastic case material with special color"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"Fashional and user-friendly"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"Corporate identity clear in design"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"Logo and colors present"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition location finding"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"New materials"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"Fancy strawberry design"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"Basic functions for a television (no teletext)"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"Limited number of buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"Programmable options for favorite channels and volume setti` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"Easier switching"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"No need to point at specific items"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"Concave keys for interest"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Discuss technical points in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"Collect information about content gathering"` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"Use the whiteboard for drawing concepts"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"Teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT/Interactive Display"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"Speech recognition (initially considered too expensive/comp` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"No use of Teletext, as internet is preferred."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"The remote control will only be used for television, not fo` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The image of the society (Real Reaction) must be recognizab` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"Stifled for creativity by the company in restricting us onl` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"Didn't have a whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"No internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"Digital pens were pretty cool and awesome"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"Laptops for receiving everything were extremely handy and w` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"Shared network for putting all information"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Listened to everybody"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"Everybody could say what they thought"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Team work very strong"` |
| `key_discussion_points[]` (4) | ami | `"Review of available prices, specialties, and complexity of ` | `"Review of available prices and specialties of other remote ` |
| `key_discussion_points[]` (4) | ami | `"Need for a good look and design"` | `"Assessment of complexity of use compared to other remote co` |
| `key_discussion_points[]` (4) | ami | `"Discussion on optimal size to avoid being too big/clunky or` | `"Emphasis on good design and look for user interaction with ` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"Numbered buttons (9+1)"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"Roller/slider for channels"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"Hierarchical structure with category buttons (e.g., Movies,` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of people find their remote controls ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% of people would spend more money if it looked better"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"75% of users say they 'zap' a lot (use remote regularly)"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"Double-curved design"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"Rubber grip"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"Articulation for handedness"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case material"` | `"Case design"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case design"` | `"Case material/grip"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"locator/homing feature"` | `"Case design"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"plastic"` | `"Single-curved design"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"single curve, solid unit"` | `"Plastic casing"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"removed"` | `"Solid unit (single-curved)"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction to meet budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction to meet budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction to meet budget constraints"` |
| `technical_challenges[]` (4) | ami | `"Cost of including a lot of technology like speech recogniti` | `"Cost of including a lot of technology"` |
| `technical_challenges[]` (4) | ami | `"Compatibility of speech interface with a trendy, slim remot` | `"Size of the remote control for a speech recognition system"` |
| `technical_challenges[]` (4) | ami | `"Technical difficulty of browsing by content compared to bro` | `"Difficulty in gathering data from programs/contents for con` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Treble"` | `"Audio settings (Mono/Stereo)"` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Bass"` | `"Pitch"` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Mono/Stereo"` | `"Bass"` |
| `initial_agenda_overview[].item_description` (4) | ami | `"Three presentations from Industrial Designer, User Interfac` | `"Presentation from Industrial Designer"` |
| `initial_agenda_overview[].item_description` (4) | ami | `"New Product Requirements"` | `"Presentation from User Interface Designer"` |
| `initial_agenda_overview[].item_description` (4) | ami | `"Decision on the remote control functions"` | `"Presentation from Marketing Expert"` |
| `initial_agenda_overview[].timestamp_start` (4) | ami | `"1:25"` | `"[1:28]"` |
| `initial_agenda_overview[].timestamp_start` (4) | ami | `"1:45"` | `"[1:28]"` |
| `initial_agenda_overview[].timestamp_start` (4) | ami | `"1:47"` | `"[1:35]"` |
| `financial_summary.cost_adjustments[].cost_impact` (3) | ami | `2.0` | `-2` |
| `financial_summary.cost_adjustments[].cost_impact` (3) | ami | `3.0` | `-1` |
| `financial_summary.cost_adjustments[].cost_impact` (3) | ami | `3.0` | `-1` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.7615**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 12.25, 'mean_s': 0.175, 'single_req_s': 0.793, 'mean_out_tok': 154.5, 'max_out_tok': 206, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.count_large_lines` (4) | ledger_long | `7` | `6` |
| `analysis.count_large_lines` (4) | modern | `2` | `3` |
| `analysis.count_large_lines` (4) | modern | `1` | `2` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `1010767.39` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `718547.51` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1478707.17` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `38` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `23` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `30` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `40` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `40` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `42` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `33390.38` | `33206.92` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `504606.88` | `566353.53` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `266228.48` | `248687.12` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `64038019.61` | `64000000.96` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `295427.81` | `293240.01` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `176841.22` | `452173.62` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `11` | `9` |
| `analysis.lines_10k_or_more` (3) | ledger_long | `8` | `7` |
| `analysis.lines_10k_or_more` (3) | modern | `4` | `5` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `280500.05` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `480000.01` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `500000.01` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `101505.12` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `100500.05` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `52050.08` |
| `analysis.first_month_debit_total` (3) | debit_credit_cols | `341526.8` | `350500.55` |
| `analysis.first_month_debit_total` (3) | narration_table | `384050.76` | `385154.29` |
| `analysis.first_month_debit_total` (3) | narration_table | `318568.46` | `223000.51` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1302605.73` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1341498.09` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `885000.15` |
| `computed_figures.count_large_debits` (3) | debit_credit_cols | `40` | `41` |
| `computed_figures.count_large_debits` (3) | debit_credit_cols | `32` | `30` |
| `computed_figures.count_large_debits` (3) | narration_table | `27` | `25` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `170657.37` | `160127.37` |
| `computed_figures.total_atm_withdrawals` (3) | debit_credit_cols | `141161.38` | `158300.37` |
| `computed_figures.total_atm_withdrawals` (3) | narration_table | `117977.2` | `137977.2` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `351096.22` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `505000.06` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `577777.53` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `81000.05` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `60050.04` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `50050.55` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `102000.05` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `45000.51` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `51000.01` |
| `computed_figures.charges_total` (3) | debit_credit_cols | `463.96` | `513.96` |
| `computed_figures.charges_total` (3) | narration_table | `522.52` | `552.42` |
| `computed_figures.charges_total` (3) | narration_table | `439.48` | `436.4` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `60400.11` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `51500.12` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `51500.01` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `616873.5` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1116063.88` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `1317579.05` |
| `analysis.discount_total` (2) | ledger_long | `1655988.64` | `15500.52` |
| `analysis.discount_total` (2) | classic_gst | `415.18` | `275.89` |
| `analysis.lines_taxed_5_or_less` (2) | ledger_long | `6` | `7` |
| `analysis.lines_taxed_5_or_less` (2) | ledger_long | `4` | `3` |
| `analysis.total_discount_given` (2) | ledger_long | `17640.42` | `15000.52` |
| `analysis.total_discount_given` (2) | classic_gst | `21.71` | `21.17` |
| `analysis_discount_total` (2) | ledger_long | `3133.42` | `10000.02` |
| `analysis_discount_total` (2) | classic_gst | `15454.15` | `1000.05` |
| `computedFigures.countLargeTransactions` (2) | debit_credit_cols | `44` | `40` |
| `computedFigures.countLargeTransactions` (2) | narration_table | `26` | `34` |
| `computedFigures.otherDebitsTotal` (2) | debit_credit_cols | `850598.14` | `850500.01` |
| `computedFigures.otherDebitsTotal` (2) | narration_table | `1097187.66` | `1111033.31` |
