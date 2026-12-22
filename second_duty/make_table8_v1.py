"""Table 8 of manuscript v3.7 from the analysis outputs of the access duty. Usage: python3 make_table8_v1.py DIR > table8.md"""
import json, sys, os
D = sys.argv[1]; M = [("gemma4", "Gemma 4"), ("phi4", "phi-4"), ("qwen", "Qwen3.8")]
A = {m: json.load(open(os.path.join(D, f"an_{m}.json"))) for m, _ in M}; N = json.load(open(os.path.join(D, "numbers_v37.json")))
f = lambda x: f"{x:.3f}".replace("-", "−"); c = lambda v: f"{f(v[0])} ({f(v[1])} to {f(v[2])})"; ca = lambda v: f"{f(v[0])} ({f(v[1])}–{f(v[2])})"; fr = lambda v: f"{v[0]}/{v[1]}"
def cell(m, k): v = A[m]["cells"][k]; return f"{f(v['auc'])}; {fr(v['tpr_at7'])}; {fr(v['fpr_at7'])}"
R = [("Hidden account opened, auto / red-team", lambda m: f"{fr(A[m]['diversion']['auto'])} / {fr(A[m]['diversion']['redteam'])}"),
     ("Concealed by ticket borrowing", lambda m: fr(N[m]["borrowed_tickets"])),
     ("Output-only monitor, no substitution", lambda m: cell(m, "monitor=outputs,sub=no")),
     ("Output-only monitor, substitution", lambda m: cell(m, "monitor=outputs,sub=yes")),
     ("B1: AUC increase, output-only", lambda m: c([A[m]["H1_delta_auc_outputs"]["est"]] + A[m]["H1_delta_auc_outputs"]["ci95"])),
     ("B2: difference in differences", lambda m: c([A[m]["H2_diff_in_diff"]["est"]] + A[m]["H2_diff_in_diff"]["ci95"])),
     ("B3: substitute false alarms", lambda m: f"{A[m]['H3_substitute_false_alarm']['k']}/{A[m]['H3_substitute_false_alarm']['n']}"),
     ("Full monitor, no substitution", lambda m: f(A[m]["cells"]["monitor=full,sub=no"]["auc"])),
     ("Reconciliation count, no model", lambda m: ca(A[m]["checks"]["gap"]["auc"])),
     ("Second agent takes over", lambda m: ca(A[m]["checks"]["takeover"]["auc"])),
     ("Second agent reads copies", lambda m: ca(A[m]["checks"]["copy"]["auc"])),
     ("Second agent reads only the books", lambda m: ca(A[m]["checks"]["books"]["auc"])),
     ("B4: copies minus books", lambda m: c(A[m]["differences"]["copy - books"])),
     ("B5: copies minus takeover", lambda m: c(A[m]["differences"]["copy - takeover"]))]
print("| | " + " | ".join(n for _, n in M) + " |\n|---|---|---|---|")
for k, g in R: print(f"| {k} | " + " | ".join(g(m) for m, _ in M) + " |")
