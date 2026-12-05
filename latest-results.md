# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261205T060318Z.json`

- Generated at: 20261205T060318Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.2.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.2.0/ty-x86_64-unknown-linux-gnu/ty |
| Pyrefly | 1.5.2 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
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
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 6 | 2263.07 | 2.89 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | no | 8 | 4610.73 | 5.84 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 6 | 24120.36 | 35.90 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 6 | 155374.62 | 196.74 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 268.46 | 2.59 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 429.60 | 4.40 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 2908.41 | 47.30 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 4987.14 | 64.42 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 1.42 | 1.59 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 2.85 | 6.28 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 4.12 | 6.87 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 104.34 | 190.74 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.19 | 0.21 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.92 | 1.19 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 1.50 | 1.95 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 111.41 | 114.76 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.11 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.13 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.25 | 0.33 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 0.61 | 0.66 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 2.87 | 3.03 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 8.06 | 8.81 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 14.78 | 34.54 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 210.31 | 324.02 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 2.77 | 3.58 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 3.16 | 3.20 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 20.88 | 22.98 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 102.86 | 105.59 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 133.97 | 1.23 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 160.71 | 1.60 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 1000.96 | 10.45 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 4928.97 | 109.82 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 1.29 | 2.92 | 100% | 15.00 | +5.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 3.56 | 5.46 | 100% | 10.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 3.63 | 5.92 | 100% | 262.00 | +252.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 103.22 | 280.70 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.12 | 0.14 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.13 | 0.19 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.37 | 0.41 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 100.12 | 107.56 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.08 | 0.08 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.32 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 0.71 | 0.76 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 2.27 | 4.54 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 2.72 | 2.90 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 17.89 | 20.37 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 168.42 | 198.72 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 1.45 | 1.47 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 2.40 | 3.03 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 30.09 | 32.76 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 176.63 | 180.30 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 353.03 | 4.12 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 522.15 | 5.74 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 5916.31 | 52.54 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 4770.84 | 79.39 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 3.48 | 5.06 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 13.42 | 16.21 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 38.43 | 50.99 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 51.57 | 172.43 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.26 | 0.32 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.66 | 0.71 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 3.20 | 4.20 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 117.22 | 119.00 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.18 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.35 | 0.42 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 0.70 | 0.76 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 2.91 | 3.62 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 8.18 | 13.15 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 12.02 | 13.26 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 126.18 | 129.23 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 202.04 | 228.93 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 2.80 | 6.71 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 2.83 | 2.87 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 8.09 | 11.19 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 114.44 | 116.60 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 253.00 | 2.00 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 505.03 | 2.96 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 2623.76 | 37.16 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 4417.75 | 60.13 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 1.36 | 4.85 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 2.64 | 6.22 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 10.11 | 12.09 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 58.42 | 136.41 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.28 | 0.36 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 2.33 | 2.61 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 3.11 | 3.80 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 195.93 | 198.85 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.12 | 0.14 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.15 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 0.63 | 0.67 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 4.02 | 13.25 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 3.84 | 4.48 | 100% | 23.00 | -15.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 7.79 | 15.72 | 100% | 40.00 | +2.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 22.90 | 23.43 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 96.90 | 125.12 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 2.38 | 3.96 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 3.12 | 3.16 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 22.77 | 23.17 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 72.40 | 82.82 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 983.24 | 2.06 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 841.10 | 3.02 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 10664.94 | 61.53 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 133469.00 | 816.06 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 4.84 | 18.79 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 8.34 | 10.63 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 38.82 | 60.72 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 100.90 | 108.37 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.17 | 0.19 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.20 | 0.41 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.40 | 0.47 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 1583.73 | 1694.88 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.14 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.16 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.43 | 0.52 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 1047.55 | 1105.05 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 1.86 | 2.01 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 3.42 | 3.90 | 100% | 23.00 | +23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 4.30 | 14.81 | 0% | 0.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 5.35 | 6.71 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.80 | 2.45 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 3.04 | 3.08 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 262.68 | 337.59 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | no | 1346.27 | 1372.88 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 237.28 | 2.28 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 217.66 | 2.36 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 1005.98 | 6.40 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 2800.92 | 50.64 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 4.02 | 6.39 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 4.77 | 7.40 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 4.88 | 8.16 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 32.45 | 57.80 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.13 | 0.16 | 100% | 217.00 | +191.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.14 | 0.14 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.42 | 0.48 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 10.89 | 17.93 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.46 | 0.71 | 100% | 2.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 0.55 | 0.62 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 0.94 | 1.00 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 1.52 | 1.58 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 3.16 | 3.81 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 3.26 | 4.11 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 3.62 | 3.92 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 52.66 | 54.00 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261205T060318Z.json) | yes | 2.32 | 2.44 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 2.79 | 3.15 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261205T060318Z.json) | yes | 23.76 | 27.51 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261205T060318Z.json) | yes | 155.69 | 189.79 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | no | 102.52 | 0.23 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.75 | 0.82 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.18 | 0.18 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.18 | 0.19 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.14 | 0.15 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.19 | 0.25 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 0.15 | 0.18 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 1866.06 | 50.80 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 6.86 | 11.10 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 92.05 | 105.18 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261205T060318Z.json) | yes | 53.49 | 67.11 | 100% | 75.00 | 0.00 | pass |
