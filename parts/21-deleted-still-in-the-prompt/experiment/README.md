# Experiment

`forget_me.py` is the short version: stdlib only, no API key. It builds the prompt for the four turns after the customer withdraws her number, with delete only and with delete plus redact, and checks whether the number is still in each prompt.

    python3 forget_me.py

The full version follows.

This part's build-first is `lab/m5_state` in this vault (a 40-turn support chat run through four memory strategies under a 2,000-token budget, no model called). `run_log.txt` is the output on Abhishek's Mac, Oct 29 2026.

Reproduce from `lab/`:

    python -m m5_state.run --turn 16 --redact
    python -m m5_state.run --turn 18 --redact

`forgot #` = whether the withdrawn number (given at turn 8, withdrawn at turn 15) is absent from that turn's prompt.
