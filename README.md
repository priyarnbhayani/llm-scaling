# LLM scaling laws

Compare language models on loss, perplexity and latency alongside parameter count. This coursework explores the limits of extrapolating from small models.

## Notebook guide

Open these files in Jupyter. Saved cell outputs and execution metadata have been cleared. Review data paths, model downloads and API calls before running.

- [Scaling_laws_lab](notebooks/Scaling_laws_lab.ipynb)

This source selection excludes the original data, credentials and model weights. Some experiments require additional local inputs.

## Running the notebooks

Review the dataset specifications and model list before downloading weights. Filter empty samples, then record the split, context length and tokenizer used for each perplexity estimate. Report latency with the hardware and generation length. Tokenization changes the unit of perplexity, so cross-model differences need careful interpretation.

Use a separate environment for this project. Install the main packages with `python -m pip install jupyterlab -r requirements.txt`. Run `python check_example.py` to check `drop_empty` on small inputs without loading a model or reading the study data. Open the notebooks with `jupyter lab`. Check any installation cells against your hardware before running them.
