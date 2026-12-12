# Report for run `r001_schematron_8b`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.5013,
      "value_token_f1": 0.5013,
      "schema_compliance": 0.9359,
      "hier_path_recall": 0.9359,
      "path_set_f1": 0.9359,
      "type_precision": 0.8282,
      "strict_json_em": 0.0,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 3.07,
        "mean_s": 0.102,
        "single_req_s": 0.588,
        "mean_out_tok": 126.5,
        "max_out_tok": 151,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.2895,
      "value_token_f1": 0.3788,
      "schema_compliance": 0.9,
      "hier_path_recall": 0.8763,
      "path_set_f1": 0.8331,
      "type_precision": 0.8406,
      "strict_json_em": 0.0,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 20.65,
        "mean_s": 0.688,
        "single_req_s": 0.461,
        "mean_out_tok": 339.4,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.3711,
      "value_token_f1": 0.3995,
      "schema_compliance": 0.9701,
      "hier_path_recall": 0.9595,
      "path_set_f1": 0.953,
      "type_precision": 0.6779,
      "strict_json_em": 0.0,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 9.61,
        "mean_s": 0.137,
        "single_req_s": 0.646,
        "mean_out_tok": 155.2,
        "max_out_tok": 192,
        "over_5s": 0
      }
    }
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.4905,
    "value_token_f1": 0.4939,
    "schema_compliance": 0.9365,
    "hier_path_recall": 0.9355,
    "path_set_f1": 0.9341,
    "type_precision": 0.822
  },
  "value_accuracy_unweighted_mean": 0.3873
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.5013**
- schema compliance: 0.9359  |  not JSON: 2  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.07, 'mean_s': 0.102, 'single_req_s': 0.588, 'mean_out_tok': 126.5, 'max_out_tok': 151, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `0` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `0` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `0` |
| `computedFigures.totalUnits` (4) | order_thread | `125` | `0` |
| `computedFigures.totalUnits` (4) | order_thread | `135` | `100` |
| `computedFigures.totalUnits` (4) | order_thread | `247` | `42` |
| `analysis.total_units` (4) | order_thread | `21` | `0` |
| `analysis.total_units` (4) | order_thread | `374` | `0` |
| `analysis.total_units` (4) | order_thread | `497` | `null` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `0` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `null` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `0` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `123121.77` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `0` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `0` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `null` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `0` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `null` |
| `analysis.discount_won` (3) | order_thread | `82.9` | `0` |
| `analysis.discount_won` (3) | order_thread | `3.12` | `0` |
| `analysis.discount_won` (3) | order_thread | `289.8` | `0` |
| `analysis.cancelled_item_count` (3) | order_thread | `0` | `1` |
| `analysis.cancelled_item_count` (3) | order_thread | `0` | `1` |
| `analysis.cancelled_item_count` (3) | order_thread | `0` | `null` |
| `computed_figures_total_units` (3) | order_thread | `141` | `0` |
| `computed_figures_total_units` (3) | order_thread | `239` | `0` |
| `computed_figures_total_units` (3) | order_thread | `264` | `0` |
| `computed_figures_discount_won` (3) | order_thread | `23.2` | `0` |
| `computed_figures_discount_won` (3) | order_thread | `0` | `null` |
| `computed_figures_discount_won` (3) | order_thread | `150` | `0` |
| `computed_figures_total_final_quantity` (3) | order_thread | `267` | `null` |
| `computed_figures_total_final_quantity` (3) | order_thread | `391` | `291` |
| `computed_figures_total_final_quantity` (3) | order_thread | `152` | `0` |
| `computed_figures_value_of_cancelled_items` (3) | order_thread | `0` | `null` |
| `computed_figures_value_of_cancelled_items` (3) | order_thread | `22692` | `null` |
| `computed_figures_value_of_cancelled_items` (3) | order_thread | `22918` | `0` |
| `computed_figures.total_units` (2) | order_thread | `79` | `57` |
| `computed_figures.total_units` (2) | order_thread | `262` | `12` |
| `computed_figures.cancelled_items_value` (2) | order_thread | `32186` | `31936.86` |
| `computed_figures.cancelled_items_value` (2) | order_thread | `55.7` | `null` |
| `analysis.totalUnits` (2) | order_thread | `158` | `12` |
| `analysis.totalUnits` (2) | order_thread | `170` | `0` |
| `analysis.discountWon` (2) | order_thread | `46.22` | `0` |
| `analysis.discountWon` (2) | order_thread | `536.91` | `0` |
| `computedFigures.cancelledItemsValue` (2) | order_thread | `113663` | `11366.3` |
| `computedFigures.cancelledItemsValue` (2) | order_thread | `89604` | `0` |
| `initial_delivery_date` (2) | order_thread | `null` | `"2026-08-18"` |
| `initial_delivery_date` (2) | order_thread | `null` | `"2026-08-04"` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `0` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `0` |
| `computedFigures.renegotiationSaving` (2) | order_thread | `123000` | `0` |
| `computedFigures.renegotiationSaving` (2) | order_thread | `2728.5` | `0` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `0` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `null` |
| `computed_figures_items_cancelled` (2) | order_thread | `1` | `2` |
| `computed_figures_items_cancelled` (2) | order_thread | `0` | `1` |
| `computed_figures_renegotiation_saving` (2) | order_thread | `731.3` | `0` |
| `computed_figures_renegotiation_saving` (2) | order_thread | `637.5` | `null` |
| `computed_figures_highest_priced_item` (2) | order_thread | `"Tally Prime Silver Single User Perpetual License"` | `"Pneumatic Cylinder 50mm Bore x 100mm Stroke ISO 15552"` |
| `computed_figures_highest_priced_item` (2) | order_thread | `"Cuplock Scaffolding Rental per Set"` | `"Split AC 1.5 Ton Servicing (Wet Wash) - 100 Nos"` |
| `computed_figures_items_changed` (2) | order_thread | `1` | `2` |
| `computed_figures_items_changed` (2) | order_thread | `1` | `2` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.2895**
- schema compliance: 0.9  |  not JSON: 3  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 20.65, 'mean_s': 0.688, 'single_req_s': 0.461, 'mean_out_tok': 339.4, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Hates when there are four different buttons to turn on the ` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"Does not like having all different remotes combined togethe` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"Prefers a device to help find the remote."` |
| `design_feedback[].feedback_items[].type` (14) | ami | `"suggestion"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (14) | ami | `"question"` | `"preference"` |
| `design_feedback[].feedback_items[].type` (14) | ami | `"suggestion"` | `"preference"` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"A lot of buttons"` | `"A lot of buttons that are not used or are complex."` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Always lose them"` | `"Buttons are hard to find and use."` |
| `currentRemoteControlCriticisms[]` (9) | ami | `"Complex"` | `"Remotes are boring to use."` |
| `financialAssessment.keyComponents[]` (8) | ami | `"voice sensor"` | `"Voice sensor chip"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"Plastic case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"Special color buttons"` |
| `key_discussion_points[]` (8) | ami | `"Need for neat features to justify the price"` | `"The product needs to be trendy and have a lot of features t` |
| `key_discussion_points[]` (8) | ami | `"Consideration of color options beyond basic grey or black"` | `"Most remote controls are basic and grey/black; a unique des` |
| `key_discussion_points[]` (8) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"A key feature could be a whistle or keyring to prevent loss` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to press buttons, as the main function."` | `"Make the new remote control device more user-friendly and t` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Robust and not easily damaged."` | `"Make the buttons easy to press, as some remote controls hav` |
| `design_suggestions[].suggestion_description` (8) | ami | `"Easy to use and see."` | `"The device should be robust and not get damaged easily."` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Fancy"` | `"FANCY"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Technology"` | `"TECHNOLOGY"` |
| `prototype_evaluation.criteria_scores[].criterion` (7) | ami | `"Robustness"` | `"ROBUSTNESS"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"switching channels"` | `"Switching channels"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"volume controls"` | `"Volume control"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"teletext"` | `"Teletext access"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"Make the remote control fashionable and visually appealing"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"Balance functionality and form"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"Keep the design simple and user-friendly"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Strawberry-shaped remote control"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"Fruit-scented remote control"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"Hand dynamo for power generation"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"Speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"Limited number of buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"Programmable options (e.g., favorite channels, volume setti` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"Interchangeable fascias for personalization"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"Illuminated for use in dark rooms"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"Should be attractive and visually distinctive"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Nick"` | `"Alastair"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Alastair"` | `"Nick"` |
| `design_suggestions[].speaker_name` (6) | ami | `"Louisa"` | `"Nick"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Assign roles to each person for the project"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"Gather information and discuss in the next meeting"` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"Reflect on the discussion and technical challenges"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"TFT/LCD display"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"Teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"Whistling recognition"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"The remote control will not use Teletext; instead, it will ` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"The remote control will only be used for television, not fo` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The product must have a recognizable image and color scheme` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"The team felt stifled for creativity by being restricted to` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"There was limited room for creativity due to the company's ` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"The team had to work with a limited set of materials and to` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"Laptops were handy and wireless."` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"Shared network for collaboration."` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"Digital pens were fun and useful."` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Strong team work"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"Creativity"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Good leadership"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"Numbered buttons (e.g., 9+1 or 10+1)"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"Hierarchical structure (e.g., Discovery, Movies, Documentar` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"Roller/slider for channel selection"` |
| `design_feedback[].speaker_id` (4) | ami | `"SPEAKER_00"` | `"00"` |
| `design_feedback[].speaker_id` (4) | ami | `"SPEAKER_03"` | `"03"` |
| `design_feedback[].speaker_id` (4) | ami | `"SPEAKER_02"` | `"02"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of users find their current remotes ugly and would spen` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"75% of users use multiple remotes for different devices and` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"75% of users only use 10% of the buttons on their remotes."` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"Double curved design with articulation and rubber grip exte` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"LCD display and advanced chip for multiple features"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"Rubber grip and ergonomic design"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case material"` | `"Design shape and ergonomics"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case design"` | `"LCD display and advanced chip"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"locator/homing feature"` | `"Rubber grip and ergonomic shape"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"plastic"` | `"Single curved design with rubber grip only on the middle se` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"single curve, solid unit"` | `"LCD display retained, but advanced chip and some features r` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"removed"` | `"Rubber grip only on the middle section, less ergonomic"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.3711**
- schema compliance: 0.9701  |  not JSON: 2  |  schema failures: 0
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 9.61, 'mean_s': 0.137, 'single_req_s': 0.646, 'mean_out_tok': 155.2, 'max_out_tok': 192, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_top_rate` (8) | ledger_long | `33390.38` | `null` |
| `analysis.taxable_at_top_rate` (8) | ledger_long | `504606.88` | `null` |
| `analysis.taxable_at_top_rate` (8) | ledger_long | `266228.48` | `5728279.95` |
| `analysis.taxable_at_5_or_less` (7) | ledger_long | `64038019.61` | `null` |
| `analysis.taxable_at_5_or_less` (7) | ledger_long | `295427.81` | `null` |
| `analysis.taxable_at_5_or_less` (7) | ledger_long | `176841.22` | `null` |
| `analysis.count_large_lines` (6) | ledger_long | `8` | `null` |
| `analysis.count_large_lines` (6) | ledger_long | `8` | `null` |
| `analysis.count_large_lines` (6) | ledger_long | `7` | `1` |
| `analysis.gst_total` (6) | ledger_long | `84653.37` | `null` |
| `analysis.gst_total` (6) | ledger_long | `913651.76` | `9136517.76` |
| `analysis.gst_total` (6) | ledger_long | `303891.73` | `30789173` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `40` | `0` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `32` | `1` |
| `computed_figures.count_large_debits` (5) | debit_credit_cols | `38` | `0` |
| `computed_figures.minimum_balance` (5) | debit_credit_cols | `443.92` | `169983.38` |
| `computed_figures.minimum_balance` (5) | debit_credit_cols | `147146.3` | `null` |
| `computed_figures.minimum_balance` (5) | debit_credit_cols | `213823.08` | `0` |
| `analysis.lowest_balance_date` (5) | debit_credit_cols | `"2026-02-06"` | `null` |
| `analysis.lowest_balance_date` (5) | debit_credit_cols | `"2026-05-09"` | `null` |
| `analysis.lowest_balance_date` (5) | debit_credit_cols | `"2026-03-21"` | `null` |
| `analysis.discount_total` (4) | ledger_long | `1655988.64` | `null` |
| `analysis.discount_total` (4) | ledger_long | `0` | `null` |
| `analysis.discount_total` (4) | modern | `0` | `null` |
| `analysis.total_discount_given` (4) | ledger_long | `17640.42` | `null` |
| `analysis.total_discount_given` (4) | ledger_long | `0` | `null` |
| `analysis.total_discount_given` (4) | modern | `0` | `null` |
| `analysis.lines_10k_or_more` (4) | ledger_long | `11` | `4` |
| `analysis.lines_10k_or_more` (4) | ledger_long | `8` | `2` |
| `analysis.lines_10k_or_more` (4) | modern | `4` | `1` |
| `analysis.tax_on_18_percent_lines` (4) | ledger_long | `827465.6` | `7628056` |
| `analysis.tax_on_18_percent_lines` (4) | modern | `4431.31` | `null` |
| `analysis.tax_on_18_percent_lines` (4) | modern | `4619.99` | `15086735` |
| `computed_figures.first_month_debit_total` (4) | debit_credit_cols | `1112272.51` | `0` |
| `computed_figures.first_month_debit_total` (4) | debit_credit_cols | `163942.85` | `163988.43` |
| `computed_figures.first_month_debit_total` (4) | debit_credit_cols | `1317714.51` | `0` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `0` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `756225.25` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `null` |
| `computed_figures.biggest_credit_amount` (4) | debit_credit_cols | `242142.87` | `0` |
| `computed_figures.biggest_credit_amount` (4) | debit_credit_cols | `283805.43` | `229051.45` |
| `computed_figures.biggest_credit_amount` (4) | narration_table | `282927.98` | `1293794` |
| `analysis.first_month_debit_total` (4) | debit_credit_cols | `341526.8` | `135097.17` |
| `analysis.first_month_debit_total` (4) | narration_table | `930399.06` | `0` |
| `analysis.first_month_debit_total` (4) | narration_table | `384050.76` | `145880.18` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `34` | `0` |
| `analysis.debits_5000_or_more` (4) | debit_credit_cols | `27` | `null` |
| `analysis.debits_5000_or_more` (4) | narration_table | `31` | `0` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `66364.19` | `0` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `170657.37` | `756225.25` |
| `computed_figures.total_atm_withdrawals` (4) | debit_credit_cols | `141161.38` | `0` |
| `computed_figures.balance_change` (4) | debit_credit_cols | `444181.18` | `633331.99` |
| `computed_figures.balance_change` (4) | debit_credit_cols | `536972.25` | `null` |
| `computed_figures.balance_change` (4) | narration_table | `432379.13` | `0` |
| `analysis.atm_withdrawal_total` (4) | debit_credit_cols | `61303.47` | `null` |
| `analysis.atm_withdrawal_total` (4) | debit_credit_cols | `136522.5` | `0` |
| `analysis.atm_withdrawal_total` (4) | narration_table | `170522.65` | `0` |
| `computed_figures.charges_total` (4) | debit_credit_cols | `463.96` | `0` |
| `computed_figures.charges_total` (4) | narration_table | `200.65` | `0` |
| `computed_figures.charges_total` (4) | narration_table | `522.52` | `null` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `null` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `0` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `0` |
| `analysis_lines_taxed_5_or_less` (3) | ledger_long | `6` | `4` |
| `analysis_lines_taxed_5_or_less` (3) | ledger_long | `6` | `7` |
| `analysis_lines_taxed_5_or_less` (3) | classic_gst | `0` | `3` |
| `analysis.gst_18_total` (3) | ledger_long | `88931.3` | `null` |
| `analysis.gst_18_total` (3) | ledger_long | `24624.92` | `null` |
| `analysis.gst_18_total` (3) | classic_gst | `0` | `1016` |
| `analysis.lines_taxed_5_or_less` (3) | ledger_long | `6` | `null` |
| `analysis.lines_taxed_5_or_less` (3) | ledger_long | `4` | `null` |
| `analysis.lines_taxed_5_or_less` (3) | ledger_long | `6` | `7` |
| `analysis.total_tax` (3) | ledger_long | `3334032.29` | `null` |
| `analysis.total_tax` (3) | modern | `960434.35` | `null` |
| `analysis.total_tax` (3) | modern | `33724.81` | `1686240` |
