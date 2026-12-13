# Report for run `r009c_4b_from_base`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.9115,
      "value_token_f1": 0.9135,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9231,
      "strict_json_em": 0.1026,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 2.23,
        "mean_s": 0.074,
        "single_req_s": 0.383,
        "mean_out_tok": 111.1,
        "max_out_tok": 142,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.6188,
      "value_token_f1": 0.6892,
      "schema_compliance": 0.8667,
      "hier_path_recall": 0.8487,
      "path_set_f1": 0.8441,
      "type_precision": 0.8342,
      "strict_json_em": 0.2,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 13.43,
        "mean_s": 0.448,
        "single_req_s": 0.352,
        "mean_out_tok": 233.0,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.7536,
      "value_token_f1": 0.7732,
      "schema_compliance": 1.0,
      "hier_path_recall": 0.995,
      "path_set_f1": 0.9932,
      "type_precision": 0.9141,
      "strict_json_em": 0.1642,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 7.75,
        "mean_s": 0.111,
        "single_req_s": 0.492,
        "mean_out_tok": 154.9,
        "max_out_tok": 206,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.7552,
    "value_token_f1": 0.7807,
    "schema_compliance": 0.9774,
    "hier_path_recall": 0.9709,
    "path_set_f1": 0.9689,
    "type_precision": 0.9019
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8975,
    "value_token_f1": 0.902,
    "schema_compliance": 0.9967,
    "hier_path_recall": 0.9961,
    "path_set_f1": 0.9959,
    "type_precision": 0.9205
  },
  "value_accuracy_unweighted_mean": 0.7613
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.9115**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 2.23, 'mean_s': 0.074, 'single_req_s': 0.383, 'mean_out_tok': 111.1, 'max_out_tok': 142, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `119366.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `5405995.5` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `100000.26` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `20500.14` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `140500.2` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `500400.12` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `2000000.14` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `20000.16` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1750000.2` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `7457.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1455000.24` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76500000.22` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `15000.52` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `255409.27` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2070500.24` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1050000.27` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `55550.2` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `1000000.14` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `120000.65` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `1000000.25` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `4000000.26` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5050000.12` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `250000.14` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `50100.14` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `150500.15` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.6188**
- schema compliance: 0.8667  |  not JSON: 2  |  schema failures: 2
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 13.43, 'mean_s': 0.448, 'single_req_s': 0.352, 'mean_out_tok': 233.0, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `primaryAccessibleFunctions[]` (7) | ami | `"switching channels"` | `"Switching channels"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"volume controls"` | `"Teletext"` |
| `primaryAccessibleFunctions[]` (7) | ami | `"teletext"` | `"Volume controls"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"Make it fashionable"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"Compromise between functionality and fashion"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"Clear corporate identity"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"Speech Recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"Programmable buttons for favorite channels and settings"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"Basic TV functions (power, channel, volume)"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"Less ugly design"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"Fewer buttons for sleeker look"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"Easy to use for new users"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"Teletext functionality"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"LCD/Flat-screen interface for the remote"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"<MISSING>"` |
| `next_steps[]` (5) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Discuss technical points in the next meeting"` |
| `next_steps[]` (5) | ami | `"Check how to gather data from programs/contents"` | `"Get information and come back in the next meeting"` |
| `next_steps[]` (5) | ami | `"Work out how to get content for content-based browsing"` | `"Meet in five minutes to discuss other aspects"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"Don't use teletext anymore, use internet instead."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"Remote control will only be used for television, not for ot` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The product image (color, slogan) must be recognizable."` |
| `designPrinciples[]` (4) | ami | `"Trendy and fashionable"` | `"Organic shape (not too edgy or boxy)"` |
| `designPrinciples[]` (4) | ami | `"Easy to operate and learn"` | `"Hand-held and portable"` |
| `designPrinciples[]` (4) | ami | `"Organic shape, not edgy or computery"` | `"Simple design with few buttons"` |
| `key_discussion_points[]` (4) | ami | `"Review of available prices, specialties, and complexity of ` | `"Review of available prices and specialties of other remote ` |
| `key_discussion_points[]` (4) | ami | `"Need for a good look and design"` | `"Assessment of complexity of use compared to existing produc` |
| `key_discussion_points[]` (4) | ami | `"Discussion on optimal size to avoid being too big/clunky or` | `"Need for a good look and design"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"Numbered buttons (9+1 or 2)"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"Keyboard"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"Hierarchical structure (category buttons like Documentary, ` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% of people find their remote controls ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% of people would spend more money on a better-looking re` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"50% of users only use 10% of the buttons"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"LCD Display with advanced chip and articulated design for o` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"Rubber grip for bio-morphic form and ergonomics"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"Double curved design for optimal ergonomics"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case material"` | `"Case Material and Design"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case design"` | `"Grip Material"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"locator/homing feature"` | `"Case Curvature"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"plastic"` | `"Plastic casing with single curve design and articulation"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"single curve, solid unit"` | `"Rubber grip only on the middle grip part, with a tail exten` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"removed"` | `"Single curve design with articulation"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction to meet budget constraints"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction while maintaining some ergonomic benefits"` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction while maintaining ergonomic functionality"` |
| `keyComponentsRetained[]` (4) | ami | `"LCD display"` | `"LCD Display"` |
| `keyComponentsRetained[]` (4) | ami | `"advanced chip"` | `"Advanced Chip"` |
| `keyComponentsRetained[]` (4) | ami | `"joystick (defined as scroll wheel)"` | `"Joystick/Scroll Wheel"` |
| `technical_challenges[]` (4) | ami | `"Cost of including a lot of technology like speech recogniti` | `"Cost of including a lot of technology"` |
| `technical_challenges[]` (4) | ami | `"Compatibility of speech interface with a trendy, slim remot` | `"Feasibility of speech recognition in a slim remote control"` |
| `technical_challenges[]` (4) | ami | `"Technical difficulty of browsing by content compared to bro` | `"Technical difficulty of browsing by contents compared to ch` |
| `technicalConstraintsConsidered[]` (4) | ami | `"infrared transmission only (no receiver in remote)"` | `"Infrared transmission only (no receiving from TV)"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"cost-effectiveness"` | `"Cost constraints (avoiding Bluetooth/Radio waves)"` |
| `technicalConstraintsConsidered[]` (4) | ami | `"remote control should manage functions/menus internally (no` | `"Simplicity (avoiding too many gadgets/functions)"` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Treble"` | `"Audio settings"` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Bass"` | `"Mono/Stereo"` |
| `advanced_screen_menu_functions.sound_settings[]` (4) | ami | `"Mono/Stereo"` | `"Pitch"` |
| `initial_agenda_overview[].item_description` (4) | ami | `"Three presentations from Industrial Designer, User Interfac` | `"Three presentations from the Industrial Designer, User Inte` |
| `initial_agenda_overview[].item_description` (4) | ami | `"New Product Requirements"` | `"New product requirements."` |
| `initial_agenda_overview[].item_description` (4) | ami | `"Decision on the remote control functions"` | `"Decision on the remote control functions."` |
| `initial_agenda_overview[].timestamp_start` (4) | ami | `"1:25"` | `"[1:25]"` |
| `initial_agenda_overview[].timestamp_start` (4) | ami | `"1:45"` | `"[1:45]"` |
| `initial_agenda_overview[].timestamp_start` (4) | ami | `"1:47"` | `"[1:47]"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (3) | ami | `"Digital pens"` | `"Digital pens were cool and fun"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (3) | ami | `"Laptops (wireless)"` | `"Laptops were extremely handy and wireless"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (3) | ami | `"Shared network"` | `"Shared network for files"` |
| `materialRequirements[]` (3) | ami | `"Durable and bouncy (rubbery material)"` | `"Durable (resistant to being thrown around)"` |
| `materialRequirements[]` (3) | ami | `"Child-safe"` | `"Ergonomic feel (more 'flesh-like' than plastic)"` |
| `materialRequirements[]` (3) | ami | `"Not too many sharp corners"` | `"Safe for children (non-toxic if chewed)"` |
| `company_branding_requirements[]` (3) | ami | `"Product should be recognizable"` | `"Use company color"` |
| `company_branding_requirements[]` (3) | ami | `"Use company colors"` | `"Include company slogan 'Putting Fashion in Electronics' for` |
| `company_branding_requirements[]` (3) | ami | `"Include company slogan: 'Putting Fashion in Electronics'"` | `"<MISSING>"` |
| `featuresAbandoned[]` (3) | ami | `"USB connection"` | `"Voice Recognition"` |
| `featuresAbandoned[]` (3) | ami | `"voice response/sample speaker"` | `"Locator/Remote Finder"` |
| `featuresAbandoned[]` (3) | ami | `"hand dynamo"` | `"Teletext"` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.7536**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 7.75, 'mean_s': 0.111, 'single_req_s': 0.492, 'mean_out_tok': 154.9, 'max_out_tok': 206, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `analysis.taxable_at_top_rate` (4) | ledger_long | `33390.38` | `33166.91` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `504606.88` | `593000.52` |
| `analysis.taxable_at_top_rate` (4) | ledger_long | `266228.48` | `226357.21` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `1050772.49` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `723000.11` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1513807.2` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `32` | `31` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `38` | `40` |
| `computed_figures.count_large_debits` (4) | narration_table | `27` | `26` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `38` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `41` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `44` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `64038019.61` | `160274.38` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `295427.81` | `234237.01` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `176841.22` | `498293.64` |
| `analysis.tax_on_18_percent_lines` (3) | ledger_long | `827465.6` | `807567.6` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4431.31` | `4425.36` |
| `analysis.tax_on_18_percent_lines` (3) | modern | `4619.99` | `25666.6` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `270500.02` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `499999.94` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `500500.02` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `62500.02` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `65400.02` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `52400.02` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `75271.84` | `65852.08` |
| `computed_figures.atm_withdrawal_total` (3) | debit_credit_cols | `82458.39` | `72457.39` |
| `computed_figures.atm_withdrawal_total` (3) | narration_table | `151558.59` | `136473.52` |
| `analysis.first_month_debit_total` (3) | debit_credit_cols | `341526.8` | `350500.06` |
| `analysis.first_month_debit_total` (3) | narration_table | `384050.76` | `450500.01` |
| `analysis.first_month_debit_total` (3) | narration_table | `318568.46` | `300000.02` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1326604.76` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1359998.12` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `893000.11` |
| `analysis.debits_5000_or_more` (3) | debit_credit_cols | `34` | `31` |
| `analysis.debits_5000_or_more` (3) | debit_credit_cols | `27` | `25` |
| `analysis.debits_5000_or_more` (3) | narration_table | `30` | `34` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `300000.62` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `550000.02` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `600000.02` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `62500.02` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `52500.02` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `52500.02` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `82500.02` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `50500.02` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `60000.22` |
| `computed_figures.charges_total` (3) | debit_credit_cols | `463.96` | `464.01` |
| `computed_figures.charges_total` (3) | narration_table | `522.52` | `574.32` |
| `computed_figures.charges_total` (3) | narration_table | `439.48` | `433.4` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `51500.02` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `45400.02` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `100500.02` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `625773.59` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1114463.91` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `1268579.04` |
| `analysis.discount_total` (2) | ledger_long | `1655988.64` | `1000.22` |
| `analysis.discount_total` (2) | classic_gst | `415.18` | `0` |
| `analysis.count_large_lines` (2) | ledger_long | `8` | `10` |
| `analysis.count_large_lines` (2) | ledger_long | `8` | `9` |
| `analysis.total_discount_given` (2) | ledger_long | `17640.42` | `10500.14` |
| `analysis.total_discount_given` (2) | classic_gst | `21.71` | `21.17` |
| `analysis.lines_10k_or_more` (2) | ledger_long | `11` | `9` |
| `analysis.lines_10k_or_more` (2) | modern | `4` | `3` |
| `analysis_discount_total` (2) | ledger_long | `3133.42` | `1030.92` |
| `analysis_discount_total` (2) | classic_gst | `15454.15` | `0` |
| `computedFigures.countLargeTransactions` (2) | debit_credit_cols | `44` | `42` |
| `computedFigures.countLargeTransactions` (2) | narration_table | `26` | `30` |
| `computedFigures.otherDebitsTotal` (2) | debit_credit_cols | `850598.14` | `870000.05` |
| `computedFigures.otherDebitsTotal` (2) | narration_table | `1097187.66` | `1112533.81` |
