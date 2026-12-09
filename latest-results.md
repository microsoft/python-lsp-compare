# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261209T060401Z.json`

- Generated at: 20261209T060401Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.3.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.3.0/ty-x86_64-unknown-linux-gnu/ty |
| Pyrefly | 1.5.3 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
| pylsp-mypy | 1.15.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pylsp-mypy/venv/bin/pylsp |

## Server Notes

- **Pyright**: Requires Node.js to be installed.
- **Pyrefly**: Installed from PyPI into an isolated venv because GitHub release binaries are no longer published.
- **pylsp-mypy**: Uses python-lsp-server (pylsp) with the pylsp-mypy plugin.
- **pylsp-mypy**: LSP features like hover and completion are provided by pylsp/jedi, not mypy.
- **pylsp-mypy**: mypy contributes diagnostics only.


## Overview

| Server | Success | Benchmarks | Wall clock ms | Avg measured ms | Measured requests | Non-empty % | Failed points |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 6 | 3055.88 | 3.83 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | no | 8 | 5610.23 | 5.04 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 6 | 39250.27 | 79.04 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 6 | 256066.57 | 353.94 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 362.96 | 3.70 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 734.99 | 5.82 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 4529.18 | 76.10 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 7256.00 | 102.71 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 1.79 | 2.02 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 4.62 | 7.61 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 6.30 | 11.58 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 185.29 | 366.99 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.27 | 0.31 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 1.07 | 1.33 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 2.10 | 2.96 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 167.25 | 168.65 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.33 | 0.78 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.40 | 0.46 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 1.01 | 1.08 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 4.07 | 4.24 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 12.17 | 13.79 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 18.49 | 41.63 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 341.18 | 492.49 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.56 | 4.94 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 4.09 | 4.17 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 31.55 | 35.14 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 155.94 | 157.09 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 218.27 | 2.09 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 221.32 | 2.37 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 1429.81 | 13.84 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 7225.38 | 161.13 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 4.17 | 7.55 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 4.66 | 7.73 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 5.17 | 7.97 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 184.71 | 520.06 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.20 | 0.20 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.26 | 0.31 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.54 | 0.60 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 145.67 | 146.77 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.16 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.20 | 0.23 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.36 | 0.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 1.05 | 1.08 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.37 | 7.27 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 3.63 | 4.03 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 24.90 | 26.83 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 241.92 | 271.68 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 1.78 | 1.85 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.84 | 4.48 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 38.24 | 45.49 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 232.32 | 235.54 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 704.70 | 7.39 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 571.59 | 7.64 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 7272.43 | 131.15 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 12052.62 | 213.52 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.06 | 6.98 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 17.54 | 21.58 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 77.37 | 259.05 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 89.73 | 202.88 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.23 | 0.26 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.75 | 0.82 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 2.01 | 2.31 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 176.22 | 177.26 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.17 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.18 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.42 | 0.53 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 1.02 | 1.06 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 15.41 | 16.76 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 24.60 | 43.61 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 216.45 | 222.70 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 977.95 | 1244.32 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 3.58 | 3.66 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 8.35 | 9.38 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 11.10 | 15.54 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 172.35 | 180.64 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 447.16 | 2.10 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 344.83 | 2.66 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 3936.23 | 53.88 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 6643.22 | 97.45 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 3.37 | 8.46 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.82 | 6.08 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 19.56 | 28.55 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 113.05 | 251.51 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.35 | 0.38 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 1.19 | 1.22 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 1.77 | 2.04 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 301.36 | 308.77 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.18 | 0.20 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.30 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.49 | 0.55 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 1.31 | 1.81 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 1.34 | 1.37 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 5.14 | 5.69 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 35.84 | 36.16 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 144.54 | 190.43 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.83 | 4.77 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 4.25 | 4.35 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 35.69 | 35.77 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 103.04 | 118.02 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 1312.31 | 2.28 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 1133.01 | 4.07 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 15784.84 | 107.96 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 223217.68 | 1535.00 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 6.55 | 25.22 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 11.15 | 13.62 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 46.73 | 79.94 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 139.41 | 146.62 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.20 | 0.23 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.28 | 0.58 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.47 | 0.56 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 2873.95 | 2955.51 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.19 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.21 | 0.22 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.41 | 0.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 2095.27 | 2121.04 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 2.57 | 2.69 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.79 | 9.28 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 4.81 | 5.83 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 7.84 | 12.83 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.59 | 0.65 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 3.99 | 4.06 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 484.34 | 516.67 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | no | 2563.82 | 2585.59 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 292.10 | 3.07 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 410.97 | 5.00 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 1517.59 | 8.93 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 4451.86 | 96.19 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 4.41 | 7.92 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 6.33 | 9.62 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 12.71 | 24.95 | 100% | 276.20 | +262.20 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 65.79 | 107.61 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 0.17 | 0.19 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.51 | 0.57 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.08 | 5.42 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 53.53 | 68.08 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 0.77 | 0.92 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 1.22 | 1.30 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 2.67 | 5.30 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 59.67 | 119.42 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 3.99 | 12.33 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 4.65 | 5.61 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 4.67 | 4.94 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 85.72 | 88.68 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 2.57 | 3.26 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261209T060401Z.json) | yes | 2.96 | 3.00 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261209T060401Z.json) | yes | 34.33 | 39.69 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261209T060401Z.json) | yes | 216.23 | 219.69 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.20, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | no | 139.76 | 0.29 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.90 | 0.93 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.20 | 0.24 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.22 | 0.23 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.19 | 0.21 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.22 | 0.26 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 0.22 | 0.24 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 1772.13 | 26.08 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 11.20 | 13.97 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 60.48 | 65.13 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261209T060401Z.json) | yes | 6.55 | 6.75 | 100% | 75.00 | 0.00 | pass |
