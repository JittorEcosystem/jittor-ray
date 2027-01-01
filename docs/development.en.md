# Maintenance

[中文](development.md)

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python tools/support_matrix.py
python tools/upstream_inventory.py --checkout "$UPSTREAM_SOURCE"
```

When updating upstream, regenerate file/runtime hashes and discover executable examples from the clean pinned checkout. Preserve licenses, review task grouping and rerun affected official nodes in both environments. Record raw artifacts outside the repository, then update `support/results.json` with source identities, selected nodes, readable results and artifact hashes. Generate bilingual pages with `python tools/support_matrix.py --update`.

CI checks source integrity, evidence rejection rules and document consistency. First JIT compilation is serial; each execution uses a separate cache. Keep generated pages managed by the generator and maintain Chinese/English together.

```bash
python tools/record_results.py --candidate-tests "$STATE/official-jittor.json" --oracle-tests "$STATE/official-torch.json" --candidate-example "$STATE/candidate.json" --oracle-example "$STATE/oracle.json"
python tools/support_matrix.py --update
```

Support rows follow actual official task directories. Maintain semantic bilingual names in `support/tasks.json`; model and script variants stay in the same directory row. The local training comparison keeps its [validation record](validation.en.md#offline-training).

Task order follows implementation priority: unit tests first, then the key order in `support/tasks.json` for both support and validation pages. Explicitly place new tasks by common workflows, mainstream extensions, distributed scaling, then specialist performance or integrations; do not alphabetize or sort by verification status.

## Checking example and unit test records

Run these commands from the repository root. They inspect saved evidence and require no GPU.

```bash
python tools/support_matrix.py
python -m pytest -q tests/test_l1_baseline.py tests/test_unit_retest.py
```

The [example baseline](l1-baseline.en.md) reads `l1_baseline` in `support/results.json` and the [per-run records](../support/l1_baseline.csv). Before importing new results, verify the SHA-256 digests of the selected sources and raw reports. Keep one row per task, device and backend. Both backends must use the same official file on each selected device. Record hardware-only checks separately. The example baseline is independent of the pinned build. Unselected devices do not affect a task's outcome.

The [unit test follow-up](validation.en.md#unit-retest) reads `unit_retest`. It separates CPU, single-GPU and dual-GPU results for both backends. Match setup, call and teardown by node ID and check fallback counts in the reports. Preserve skip reasons and failed assertions. A separate correctness check cannot override a timing failure. Offline training evidence belongs only to the local example.

After changing the evidence, run `python tools/support_matrix.py --update`, check both README summaries and run the full host test suite. Repeating the experiments requires the corresponding revisions, dependencies and hardware.

The support generator also builds the installed lookup index from official source paths, `examples/arguments.csv`, `examples/workflows.json` and the special cases in `tools/example_routes.py`. Edit these inputs and run `python tools/support_matrix.py --update`. Check the wheel, CLI and source distribution with `python tools/check_package.py`. Paired retests can use a measurement script SHA-256 plus the two separate artifact digests. Retain the original reports outside Git.

The L1 example tables identify each report by the first 12 hexadecimal digits of its SHA-256 digest. Keep the complete digests in the evidence records.
