# Architecture

The system uses staged late fusion. Questionnaire, text, audio, and video branches produce branch scores and uncertainty. A quality-aware fusion model combines available branch outputs. Report generation is downstream of scoring and safety gates.

