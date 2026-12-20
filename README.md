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

Replace `gemma4` by `phi4` in the last two commands for the second model. In their output, `ours` is the odds schedule, `top`
the largest overdue amount, `llm` the monitor score, `cool4/8` and `zcool4/8` the cooldown versions with overdue amounts and
standardized counts, and `threshold` the alarm without checks. Rule P is lasting evidence, O evidence that appears once, and
R original receipts since the last check.

## Models

- Main experiment: `RedHatAI/gemma-4-31B-it-FP8-dynamic` (revision d4ab4f57) and `microsoft/phi-4` (revision 2db69c1c, FP8)
- Schedule comparison: `google/gemma-4-31B-it-qat-w4a16-ct` (revision 52f3f65b) and the same phi-4

## Notes

- The analysis plan was written before the formal runs and kept as a local file; it was not deposited in a public registry.
- The plan also names a second model, gpt-oss-20b. It was run; its records and results are not part of this repository.
- Phi-4 was added after the Gemma 4 results were known. Its results, and everything in `second_reader/` and `schedule/`, are
  exploratory.
- Comments and printed labels were shortened or translated for this release. The program logic is the one used in the study.

## License

Code: MIT License. Data, results, figures and documentation: CC BY 4.0.
