# Report for run `r009b_from_r003s`

```json
{
  "modalities": {
    "text": {
      "leaf_value_em": 0.9077,
      "value_token_f1": 0.9096,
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
        "single_req_s": 0.616,
        "mean_out_tok": 111.0,
        "max_out_tok": 138,
        "over_5s": 0
      }
    },
    "audio": {
      "leaf_value_em": 0.5656,
      "value_token_f1": 0.6516,
      "schema_compliance": 0.9667,
      "hier_path_recall": 0.9059,
      "path_set_f1": 0.9024,
      "type_precision": 0.9342,
      "strict_json_em": 0.2,
      "latency": {
        "n": 30,
        "api_errors": 0,
        "batch_total_s": 20.67,
        "mean_s": 0.689,
        "single_req_s": 0.571,
        "mean_out_tok": 232.5,
        "max_out_tok": 2048,
        "over_5s": 0
      }
    },
    "image": {
      "leaf_value_em": 0.7652,
      "value_token_f1": 0.782,
      "schema_compliance": 1.0,
      "hier_path_recall": 1.0,
      "path_set_f1": 1.0,
      "type_precision": 0.9167,
      "strict_json_em": 0.1592,
      "latency": {
        "n": 70,
        "api_errors": 0,
        "batch_total_s": 12.33,
        "mean_s": 0.176,
        "single_req_s": 0.789,
        "mean_out_tok": 154.2,
        "max_out_tok": 206,
        "over_5s": 0
      }
    }
  },
  "aggregate_challenge_weighted": {
    "leaf_value_em": 0.7534,
    "value_token_f1": 0.7796,
    "schema_compliance": 0.9943,
    "hier_path_recall": 0.984,
    "path_set_f1": 0.9834,
    "type_precision": 0.9207
  },
  "aggregate_sob_weighted": {
    "leaf_value_em": 0.8932,
    "value_token_f1": 0.8978,
    "schema_compliance": 0.9992,
    "hier_path_recall": 0.9977,
    "path_set_f1": 0.9976,
    "type_precision": 0.9231
  },
  "value_accuracy_unweighted_mean": 0.7462
}
```


## text  (30 records)

- value accuracy (leaf_value_em, weighted): **0.9077**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 3.56, 'mean_s': 0.119, 'single_req_s': 0.616, 'mean_out_tok': 111.0, 'max_out_tok': 138, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computedFigures.orderValueInr` (4) | order_thread | `118781.75` | `118426.75` |
| `computedFigures.orderValueInr` (4) | order_thread | `6485782.9` | `5500000.45` |
| `computedFigures.orderValueInr` (4) | order_thread | `99680.28` | `97200.58` |
| `computed_figures_final_order_value` (4) | order_thread | `18982.43` | `18000.52` |
| `computed_figures_final_order_value` (4) | order_thread | `151593.24` | `150220.55` |
| `computed_figures_final_order_value` (4) | order_thread | `523953.07` | `520200.22` |
| `analysis.finalOrderValue` (3) | order_thread | `1986629.7` | `1980050.22` |
| `analysis.finalOrderValue` (3) | order_thread | `19408.42` | `19000.57` |
| `analysis.finalOrderValue` (3) | order_thread | `1705850.7` | `1600000.12` |
| `analysis.final_order_value` (3) | order_thread | `7243` | `6407.3` |
| `analysis.final_order_value` (3) | order_thread | `1495493.84` | `1410000.52` |
| `analysis.final_order_value` (3) | order_thread | `76725601.07` | `76600000.04` |
| `analysis.order_value_inr` (2) | order_thread | `11183.55` | `15000.12` |
| `analysis.order_value_inr` (2) | order_thread | `257627.67` | `256000.57` |
| `computed_figures_order_value_inr` (2) | order_thread | `2093964.18` | `2050000.22` |
| `computed_figures_order_value_inr` (2) | order_thread | `968641.77` | `1000200.53` |
| `analysisOrderValueInr` (2) | order_thread | `58492.6` | `54200.4` |
| `analysisOrderValueInr` (2) | order_thread | `1044819.44` | `1000000.52` |
| `analysis_final_order_value` (2) | order_thread | `187211.55` | `140000.45` |
| `analysis_final_order_value` (2) | order_thread | `729307.05` | `700000.52` |
| `computed_figures.final_order_value` (2) | order_thread | `4332145` | `3920534.84` |
| `computed_figures.final_order_value` (2) | order_thread | `5075398.28` | `5010050.42` |
| `computedFiguresOrderValueInr` (1) | order_thread | `321506.42` | `350000.52` |
| `computed_figures.order_value_inr` (1) | order_thread | `44202.6` | `40000.54` |
| `analysis.orderValueInr` (1) | order_thread | `139193.3` | `140000.52` |
| `analysis.daysOrderToDelivery` (1) | order_thread | `48` | `20` |

## audio  (30 records)

- value accuracy (leaf_value_em, weighted): **0.5656**
- schema compliance: 0.9667  |  not JSON: 1  |  schema failures: 0
- latency: {'n': 30, 'api_errors': 0, 'batch_total_s': 20.67, 'mean_s': 0.689, 'single_req_s': 0.571, 'mean_out_tok': 232.5, 'max_out_tok': 2048, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `design_feedback[].feedback_items[].description` (24) | ami | `"Having four different buttons to press to actually turn on ` | `"Having four different buttons to turn on the TV (power, scr` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Multimedia overload from combining different remotes."` | `"Multimedia overload from combining different remotes"` |
| `design_feedback[].feedback_items[].description` (24) | ami | `"Include a device to help find lost remotes."` | `"A device to help find the remote"` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"question"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"suggestion"` | `"<MISSING>"` |
| `design_feedback[].feedback_items[].type` (16) | ami | `"suggestion"` | `"<MISSING>"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"voice sensor"` | `"Voice sensor"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"single curvature"` | `"Single curved case"` |
| `financialAssessment.keyComponents[]` (8) | ami | `"plastic case"` | `"Plastic case material with special color"` |
| `key_discussion_points[]` (7) | ami | `"Consideration of color options beyond basic grey or black"` | `"Color options beyond grey or black"` |
| `key_discussion_points[]` (7) | ami | `"Idea for a gimmick like a whistle-activated finder for lost` | `"Inclusion of a whistle feature for lost remotes"` |
| `key_discussion_points[]` (7) | ami | `"Importance of market potential and competition analysis"` | `"Market potential and competition analysis"` |
| `general_design_principles[]` (7) | ami | `"Control only one device (television)"` | `"Fashional and user-friendly"` |
| `general_design_principles[]` (7) | ami | `"User-friendly buttons"` | `"Corporate identity clear in design"` |
| `general_design_principles[]` (7) | ami | `"Fashionable design (part of interior)"` | `"Logo and colors present"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"speech recognition"` | `"Speech recognition location finding"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"location finding"` | `"New materials"` |
| `team_self_assessment.new_ideas_generated[]` (6) | ami | `"new materials"` | `"Fancy strawberry design"` |
| `agreedCoreFeatures[]` (6) | ami | `"Limited buttons"` | `"Speech recognition"` |
| `agreedCoreFeatures[]` (6) | ami | `"Basic TV functions"` | `"Limited buttons"` |
| `agreedCoreFeatures[]` (6) | ami | `"Speech recognition (small vocabulary)"` | `"Organic design"` |
| `user_centric_features[]` (6) | ami | `"Easy switching"` | `"Less ugly style"` |
| `user_centric_features[]` (6) | ami | `"Shouldn't need to point"` | `"Easier to use for new users"` |
| `user_centric_features[]` (6) | ami | `"Illuminated for dark rooms"` | `"Fewer buttons for sleeker design"` |
| `next_steps[]` (6) | ami | `"Norman and SPEAKER_02 to think about technical points and d` | `"Discuss technical points in the next meeting"` |
| `next_steps[]` (6) | ami | `"Collect information"` | `"Collect information about content gathering"` |
| `next_steps[]` (6) | ami | `"Check how to gather data from programs/contents"` | `"Draw a conceptual remote control"` |
| `rejectedFeatures[]` (5) | ami | `"All-in-one device (must be for a specific television)"` | `"Teletext"` |
| `rejectedFeatures[]` (5) | ami | `"Teletext functionality"` | `"TFT display"` |
| `rejectedFeatures[]` (5) | ami | `"Too many buttons (complex interface)"` | `"All yellow remote control"` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Do not use Teletext anymore, use Internet instead."` | `"No use of Teletext; use Internet instead."` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Remote control will only be used for Television (not for re` | `"Remote control will only be used for television (no buttons` |
| `new_product_requirements_introduced[].requirement_description` (5) | ami | `"Image of 'Real Reaction' (company) must be recognizable in ` | `"The image of the society (Real Reaction) must be recognizab` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Stifled by the company's initial restriction to only a TV r` | `"Stifled for creativity by the company itself in restricting` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"Lack of a whiteboard"` | `"Didn't have a whiteboard"` |
| `projectProcessFeedback.creativityFeedback[]` (4) | ami | `"No internet access"` | `"No internet"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Digital pens"` | `"Digital pens were pretty cool and awesome"` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Laptops (wireless)"` | `"Use of laptops for receiving everything was wireless and ex` |
| `projectProcessFeedback.technologicalMeansFeedback.positives[]` (4) | ami | `"Shared network"` | `"Shared network where we can put all of the information"` |
| `team_self_assessment.strengths[]` (4) | ami | `"listened to everybody"` | `"Team work very strong"` |
| `team_self_assessment.strengths[]` (4) | ami | `"enough room for creativity"` | `"Listened to everybody"` |
| `team_self_assessment.strengths[]` (4) | ami | `"very strong teamwork"` | `"Met on time"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Numbered buttons (1-9+)"` | `"Numbered buttons (9+1)"` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Two buttons (+/-)"` | `"Hierarchical structure (e.g., Movie button leading to movie` |
| `button_design_philosophy.channel_selection_method_discussed[]` (4) | ami | `"Categorized channels (e.g., 'Movies', 'Documentary') with L` | `"Roller/slider for channels"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who find their remote controls ugly"` | `"75% find current remotes ugly"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"People who would spend more money on a better-looking remot` | `"80% would spend more money on a better-looking remote"` |
| `key_user_feedback_statistics[].statistic` (4) | ami | `"Users who only use 10% of the buttons on their remote"` | `"75% zap a lot (use remote regularly)"` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"rubber"` | `"Rubber grip over the middle section for ergonomic, bio-morp` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"double curved"` | `"Double curved design for ergonomics."` |
| `designChangesDueToBudget[].originalSpec` (4) | ami | `"included"` | `"Remote locator (homing device) to stop remotes from being l` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case material"` | `"Casing material/grip"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"case design"` | `"Casing design"` |
| `designChangesDueToBudget[].feature` (4) | ami | `"locator/homing feature"` | `"Remote locator"` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"plastic"` | `"Plastic casing with a solid unit design, potentially retain` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"single curve, solid unit"` | `"Single curved design."` |
| `designChangesDueToBudget[].revisedSpec` (4) | ami | `"removed"` | `"Abandoned."` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction to meet budget constraints."` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction to meet budget constraints."` |
| `designChangesDueToBudget[].reasonForChange` (4) | ami | `"cost reduction"` | `"Cost reduction to meet budget constraints."` |
| `design_suggestions[].suggestion_description` (4) | ami | `"Robust and not easily damaged."` | `"Robust and won't get damaged too easily."` |
| `design_suggestions[].suggestion_description` (4) | ami | `"A combined system remote (TV/Video/DVD) to avoid having mul` | `"A combined system remote (TV, video, DVD) to avoid multiple` |
| `design_suggestions[].suggestion_description` (4) | ami | `"Better instructions to come with the remote."` | `"Better instructions with the remote."` |
| `design_suggestions[].discussion_status` (4) | ami | `"discussed, then clarified to be TV only for now"` | `"discussed, deferred for later decision"` |
| `design_suggestions[].discussion_status` (4) | ami | `"discussed, acknowledged as potentially conflicting with mul` | `"discussed, noted as potentially mutually exclusive with oth` |
| `design_suggestions[].discussion_status` (4) | ami | `"suggested"` | `"suggested, scope unclear (design of remote vs. instructions` |
| `technical_challenges[]` (4) | ami | `"Cost of including a lot of technology like speech recogniti` | `"Gathering information about program contents"` |
| `technical_challenges[]` (4) | ami | `"Compatibility of speech interface with a trendy, slim remot` | `"Browsing by contents (trickier than browsing by channels)"` |
| `technical_challenges[]` (4) | ami | `"Technical difficulty of browsing by content compared to bro` | `"Integrating speech recognition system into a trendy, slim r` |
| `technicalConstraintsConsidered[]` (4) | ami | `"infrared transmission only (no receiver in remote)"` | `"Current TVs use infrared transmitters, requiring a receiver` |
| `technicalConstraintsConsidered[]` (4) | ami | `"cost-effectiveness"` | `"Current TVs have different menu structures, making universa` |
| `technicalConstraintsConsidered[]` (4) | ami | `"remote control should manage functions/menus internally (no` | `"Building a receiver into the remote for receiving TV signal` |
| `initial_agenda_overview[].item_description` (4) | ami | `"Three presentations from Industrial Designer, User Interfac` | `"Presentation from Industrial Designer (User Interface Desig` |
| `initial_agenda_overview[].item_description` (4) | ami | `"New Product Requirements"` | `"Presentation from Marketing Expert"` |
| `initial_agenda_overview[].item_description` (4) | ami | `"Decision on the remote control functions"` | `"New Product Requirements and Decision on Remote Control Fun` |

## image  (70 records)

- value accuracy (leaf_value_em, weighted): **0.7652**
- schema compliance: 1.0  |  not JSON: 0  |  schema failures: 0
- latency: {'n': 70, 'api_errors': 0, 'batch_total_s': 12.33, 'mean_s': 0.176, 'single_req_s': 0.789, 'mean_out_tok': 154.2, 'max_out_tok': 206, 'over_5s': 0}

| field (wrong count) | layout | expected | got |
|---|---|---|---|
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1061709.81` | `1011872.29` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `695556.81` | `699027.28` |
| `computed_figures.other_debits_total` (4) | debit_credit_cols | `1491542.74` | `1497186.99` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `40` | `42` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `32` | `28` |
| `computed_figures.count_large_debits` (4) | debit_credit_cols | `38` | `40` |
| `analysis.transactions_10k_or_more` (4) | debit_credit_cols | `41` | `34` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `47` | `37` |
| `analysis.transactions_10k_or_more` (4) | narration_table | `43` | `40` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `33390.38` | `32526.38` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `504606.88` | `558516.73` |
| `analysis.taxable_at_top_rate` (3) | ledger_long | `266228.48` | `270039.28` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `64038019.61` | `64807003.92` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `295427.81` | `235346.96` |
| `analysis.taxable_at_5_or_less` (3) | ledger_long | `176841.22` | `471212.68` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `284779.31` | `235000.22` |
| `computedFigures.firstMonthDebitTotal` (3) | debit_credit_cols | `484141.78` | `420020.52` |
| `computedFigures.firstMonthDebitTotal` (3) | narration_table | `564550.01` | `600200.22` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `50562.7` | `100400.22` |
| `computed_figures.upi_debit_total` (3) | debit_credit_cols | `87664.48` | `82020.22` |
| `computed_figures.upi_debit_total` (3) | narration_table | `60874.44` | `59820.97` |
| `analysis.first_month_debit_total` (3) | debit_credit_cols | `341526.8` | `300200.02` |
| `analysis.first_month_debit_total` (3) | narration_table | `384050.76` | `382200.12` |
| `analysis.first_month_debit_total` (3) | narration_table | `318568.46` | `305000.96` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1322803.2` | `1324955.73` |
| `analysis.non_upi_debit_total` (3) | debit_credit_cols | `1334665.72` | `1351498.12` |
| `analysis.non_upi_debit_total` (3) | narration_table | `863329.45` | `840000.12` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `395701.08` | `352001.64` |
| `computed_figures.credits_in_second_month` (3) | debit_credit_cols | `589336.77` | `517340.15` |
| `computed_figures.credits_in_second_month` (3) | narration_table | `666463.78` | `664835.66` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `87832.42` | `71000.02` |
| `analysis.upi_debit_total` (3) | debit_credit_cols | `63823.49` | `59000.15` |
| `analysis.upi_debit_total` (3) | narration_table | `47125.71` | `52205.55` |
| `computed_figures.total_upi_payments` (3) | debit_credit_cols | `90532.91` | `89500.12` |
| `computed_figures.total_upi_payments` (3) | narration_table | `43027.26` | `48354.16` |
| `computed_figures.total_upi_payments` (3) | narration_table | `58553.22` | `67000.21` |
| `analysis.debits_5000_or_more` (3) | debit_credit_cols | `27` | `22` |
| `analysis.debits_5000_or_more` (3) | narration_table | `31` | `30` |
| `analysis.debits_5000_or_more` (3) | narration_table | `30` | `32` |
| `analysis.upiDebitTotal` (3) | debit_credit_cols | `53591.47` | `57000.05` |
| `analysis.upiDebitTotal` (3) | narration_table | `55123.22` | `60000.12` |
| `analysis.upiDebitTotal` (3) | narration_table | `62972.36` | `62020.04` |
| `analysis.otherDebitsTotal` (3) | debit_credit_cols | `623682.14` | `620273.56` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1101206.72` | `1099463.88` |
| `analysis.otherDebitsTotal` (3) | narration_table | `1306106.7` | `1307059.02` |
| `analysis.discount_total` (2) | ledger_long | `1655988.64` | `100000.05` |
| `analysis.discount_total` (2) | classic_gst | `415.18` | `0` |
| `analysis.total_discount_given` (2) | ledger_long | `17640.42` | `100000.34` |
| `analysis.total_discount_given` (2) | classic_gst | `21.71` | `21.42` |
| `analysis_discount_total` (2) | ledger_long | `3133.42` | `1000.92` |
| `analysis_discount_total` (2) | classic_gst | `15454.15` | `0` |
| `analysis.tax_on_18_percent_lines` (2) | modern | `4431.31` | `24618.4` |
| `analysis.tax_on_18_percent_lines` (2) | modern | `4619.99` | `25666.6` |
| `computedFigures.countLargeTransactions` (2) | debit_credit_cols | `44` | `32` |
| `computedFigures.countLargeTransactions` (2) | narration_table | `26` | `32` |
| `computedFigures.otherDebitsTotal` (2) | debit_credit_cols | `850598.14` | `870050.07` |
| `computedFigures.otherDebitsTotal` (2) | narration_table | `1097187.66` | `1093033.31` |
| `computedFigures.countLargeDebits` (2) | debit_credit_cols | `22` | `25` |
| `computedFigures.countLargeDebits` (2) | narration_table | `20` | `24` |
| `computed_figures.atm_withdrawal_total` (2) | debit_credit_cols | `75271.84` | `65952.08` |
| `computed_figures.atm_withdrawal_total` (2) | narration_table | `151558.59` | `143540.47` |
| `analysis.total_upi_payments` (2) | debit_credit_cols | `64202.58` | `62050.05` |
| `analysis.total_upi_payments` (2) | debit_credit_cols | `50645.04` | `45000.17` |
| `analysis.total_atm_withdrawals` (2) | debit_credit_cols | `144269.7` | `134269.7` |
| `analysis.total_atm_withdrawals` (2) | debit_credit_cols | `70563.01` | `70563` |
