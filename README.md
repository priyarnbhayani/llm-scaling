# LLM scaling laws

I compared DistilGPT2 with several sizes of GPT-2 to see how much I could learn about the larger models from the smaller ones. I measured how well each model predicted the next token and how long it took to respond.

In [my tests](notebooks/Scaling_laws_lab.ipynb), GPT-2 Medium had lower perplexity than the smaller models and ran faster than GPT-2 Large. Timings depend on the hardware.

## Running the notebook

Review the dataset specifications and model list before downloading weights. Filter empty samples, then record the split, context length and tokenizer used for each perplexity estimate. Report latency with the hardware and generation length. Tokenization changes the unit of perplexity, so cross-model differences need careful interpretation.

The local example tests `drop_empty` on a small sample. You can run it before downloading the models.

```sh
# In a separate Python environment
python -m pip install jupyterlab -r requirements.txt
python check_example.py
jupyter lab
```

The lab notes describe the original comparison. To regenerate the plots, check the installation cells and rerun the notebook. Saved outputs and execution counts have been cleared.
