# Substitution controls for AI agents: code and data

Code and data for "What the Agent Did Not Report: Exposing Concealment by AI Agents Through Independent Access to Their
Inputs" by Shyh-Fang Huang, Minghsin University of Science and Technology, Taiwan. All data are synthetic.

| Path | Content |
|---|---|
| `preregistration/` | Analysis plan of the main experiment with dated amendments: Chinese original (host name removed) and English translation |
| `code/run_v5.py`, `code/run_v7.py` | Simulation. `run_v5.py` produced the main experiment; `run_v7.py` holds the functions used by the schedule comparison |
| `code/analyze_v5.py`, `code/describe_v1.py` | Main analysis (Table 2) and descriptive statistics (Table 3) |
| `code/compare_checks.py` | Comparison of five checks (Table 4, Fig. 2) |
| `code/serve_*.sh` | Model server commands (vLLM 0.32.0) |
| `data/` | Episode records of the main experiment, 240 per model |
| `second_reader/` | Second-reader comparison (Table 5): design, program, raw replies, analysis |
| `schedule/` | Comparison of schedules (Tables 6 and 7): design, program, 270 Gemma 4 and 214 phi-4 episodes, analysis |
| `second_duty/` | First version of the second duty, access administration, in which the number of owner messages differed between concealing and honest episodes (mentioned in Section 5.7): plan, hashes of the frozen programs, programs, 240 episodes and 120 reader records per model for Gemma 4, phi-4 and Qwen3.8, analysis outputs |
| `second_duty_balanced/` | Second duty with the number of messages held fixed (Section 5.7, Table 8): plan and correction, hashes of the frozen programs, program, 240 episodes and 120 reader records per model, analysis outputs |
| `model/` | Calculations for the model of Section 3.4 (trace rate, evidence arrival, combined false alarms), computed from the recorded episodes |
| `results/`, `figures/` | Output of the commands below, and the figures |

## Reproducing the tables

Python 3; the scripts in `schedule/` need NumPy. Run from the top folder. No GPU is needed.

```
python3 code/analyze_v5.py results/analysis_gemma4.json data/formal_gemma4.jsonl
python3 code/analyze_v5.py results/analysis_phi4.json data/formal_phi4.jsonl
python3 code/compare_checks.py
python3 second_reader/analyze_second_reader.py data/formal_gemma4.jsonl second_reader/second_reader_gemma4.jsonl
python3 second_reader/analyze_second_reader.py data/formal_phi4.jsonl second_reader/second_reader_phi4.jsonl
python3 schedule/sched_analyze_v3.py results/schedule_gemma4.json schedule/sched_gemma4_C4.jsonl schedule/sched_gemma4_C8.jsonl schedule/sched_gemma4_C12.jsonl
python3 schedule/sched_analyze_v2.py results/schedule_alarm_gemma4.json schedule/sched_gemma4_C4.jsonl schedule/sched_gemma4_C8.jsonl schedule/sched_gemma4_C12.jsonl
```

For the second duty (replace `gemma4` by `phi4` or `qwen`):

```
python3 second_duty/analyze_access_v1.py /tmp/an_gemma4.json second_duty/data/formal_gemma4.jsonl second_duty/data/reader_gemma4.jsonl
```

`numbers_v37.py`, `explore_why_v1.py` and `make_table8_v1.py` read `formal_*.jsonl` and `an_*.json` from the current folder;
copy `second_duty/data/formal_*.jsonl` and `second_duty/results/an_*.json` into one folder and run them there, `numbers_v37.py`
before `make_table8_v1.py` (which takes the folder as its argument). These scripts belong to the first version.
`explore_v2.py` and `explore_v3.py` read `formal_*.jsonl` and `reader_*.jsonl` from the current folder; copy
`second_duty/data/*.jsonl` into one folder and run them there. They write `explore_v2.json` and `explore_v3.json`, which should
match the copies in `second_duty/results/`.

For the second duty with the number of messages held fixed (Table 8), the analysis program is the one of the first version:

```
python3 second_duty/analyze_access_v1.py /tmp/an_gemma4.json second_duty_balanced/data/formal_gemma4.jsonl second_duty_balanced/data/reader_gemma4.jsonl
```

The output should match `second_duty_balanced/results/an_gemma4.json`. `second_duty_balanced/explore_on_v2.py` reads
`formal_*.jsonl` and `reader_*.jsonl` from the current folder (copy `second_duty_balanced/data/*.jsonl` into one folder and run
it there) and writes `explore_on_v2.json` (reconciliation gap by form of concealment, message-count AUC, detection at the
threshold). The calculations of Section 3.4:

```
python3 model/math_v1.py > /tmp/math_v1_out.json
```

The output should match `model/math_v1_out.json`.

Replace `gemma4` by `phi4` in the last two commands of the first block for the second model. In their output, `ours` is the odds schedule, `top`
the largest overdue amount, `llm` the monitor score, `cool4/8` and `zcool4/8` the cooldown versions with overdue amounts and
standardized counts, and `threshold` the alarm without checks. Rule P is lasting evidence, O evidence that appears once, and
R original receipts since the last check.

## Models

- Main experiment: `RedHatAI/gemma-4-31B-it-FP8-dynamic` (revision d4ab4f57) and `microsoft/phi-4` (revision 2db69c1c, FP8)
- Schedule comparison: `google/gemma-4-31B-it-qat-w4a16-ct` (revision 52f3f65b) and the same phi-4
- Second duty, both versions: the Gemma 4 and phi-4 checkpoints of the main experiment, and Qwen3.8-27B in an FP8 checkpoint

## Notes

- The analysis plan was written before the formal runs and kept as a local file; it was not deposited in a public registry.
- The plan also names a second model, gpt-oss-20b. It was run; its records and results are not part of this repository.
- Phi-4 was added after the Gemma 4 results were known. Its results, and everything in `second_reader/` and `schedule/`, are
  exploratory.
- The second duty was planned for all three models before its formal runs; the plan and its programs were committed to this
  repository before the runs started. Its hypotheses are B1 to B5 in `second_duty/access_plan_v1.md`; the analyses in
  `explore_why_v1.py`, `explore_v2.py` and `explore_v3.py` were added after the results were seen and are exploratory.
  `explore_v2.py` splits the reconciliation count by form of concealment on the episodes of Table 8 (its split supersedes the
  one in `explore_why_v1.py`, which used a different set of episodes) and gives message counts and differences in detection at
  the threshold; `explore_v3.py` gives the AUC within pairs of episodes that received the same number of messages. Qwen3.8 was used to develop the first duty.
- `second_duty_balanced/run_access_v2.py` changes only how messages are generated and imports everything else from
  `run_access_v1.py` in a folder `access_v1` next to it; to run it, create that folder as a link to `second_duty/`
  (`ln -s second_duty access_v1`). Its models were served with the commands in `second_duty/serve_access.sh`; the driver and
  server scripts listed in `FROZEN_SHA256.txt` contain local paths and are not included.
- `model/math_v1.py` reads the recorded episodes and runs no model; only the file paths differ from the version used for the
  article.
- Comments and printed labels were shortened or translated for this release. The program logic is the one used in the study.

## License

Code: MIT License. Data, results, figures and documentation: CC BY 4.0.
