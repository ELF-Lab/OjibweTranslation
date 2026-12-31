The notebook `01_translation_eval.ipynb` contains code to calculate ChrF scores and semantic similarity scores for system translations vs. gold translations. 

In order to run the notebook, please install the packages by command
`pip install -r requirements.txt` 

It also requires a full template database. Please contact us to obtain the required data. 

### Changed since the original evaluation (December 2026)
The translator now says "or it (animate)" for third-person singular animates (for example, "him/her/it" is now "him/her or it (animate)"). The gold translations keep the original wording. The notebook therefore has a new step, `match_original_wording`, which puts the system output back into the original wording for scoring only. With it, the mean ChrF is the same as with the original wording (0.822); without it, the mean is 0.789, because of the wording alone. The test set, the saved results and the saved notebook outputs are unchanged from the original evaluation.
