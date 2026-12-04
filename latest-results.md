# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261204T060316Z.json`

- Generated at: 20261204T060316Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.1.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.1.0/ty-x86_64-unknown-linux-gnu/ty |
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
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 6 | 2203.68 | 2.42 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | no | 8 | 3821.94 | 2.95 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 6 | 23217.13 | 31.61 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 6 | 169395.22 | 231.26 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 320.47 | 2.43 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 464.62 | 4.33 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 2772.36 | 41.61 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 4831.50 | 65.30 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 1.21 | 1.52 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 3.79 | 5.09 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 3.96 | 7.65 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 97.46 | 197.26 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.15 | 0.18 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.82 | 1.17 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 1.23 | 1.30 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 112.49 | 114.14 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.15 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.26 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 0.58 | 0.63 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 2.47 | 2.78 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 8.09 | 10.33 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 14.34 | 35.42 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 183.00 | 277.05 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 2.14 | 3.15 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 2.59 | 2.78 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 20.00 | 22.96 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 113.47 | 118.98 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 116.78 | 0.60 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 143.94 | 1.24 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 1041.16 | 9.59 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 4561.28 | 99.30 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.81 | 2.45 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 2.86 | 5.08 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 3.08 | 4.75 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 98.35 | 265.92 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.09 | 0.10 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.12 | 0.16 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.37 | 0.40 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 96.10 | 96.75 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.09 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.22 | 0.27 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 0.63 | 0.68 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 1.62 | 3.72 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 2.05 | 2.25 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 17.45 | 18.36 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 153.31 | 192.38 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.34 | 0.36 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 1.09 | 1.16 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 26.84 | 31.10 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 148.13 | 152.14 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 380.44 | 4.14 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 471.85 | 4.67 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 5450.41 | 49.27 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 4582.76 | 83.51 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 3.50 | 6.12 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 11.30 | 14.19 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 49.49 | 168.46 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 73.20 | 176.24 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.11 | 0.14 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.44 | 0.49 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 1.69 | 2.51 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 113.05 | 115.52 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.08 | 0.08 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.16 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.25 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 0.57 | 0.61 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 9.79 | 11.29 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 11.00 | 13.64 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 120.86 | 123.51 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 187.02 | 202.77 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 2.08 | 2.12 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 4.36 | 6.09 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 9.14 | 11.62 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 109.87 | 111.75 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 324.37 | 1.44 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 226.44 | 1.59 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 2698.66 | 34.75 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 4030.80 | 54.26 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 1.69 | 6.19 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 2.28 | 5.95 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 11.97 | 16.09 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 38.31 | 74.25 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.20 | 0.24 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.79 | 1.02 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 1.42 | 1.55 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 191.13 | 210.35 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.09 | 0.10 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.15 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.38 | 0.56 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 0.68 | 0.88 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 1.49 | 3.13 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 3.00 | 3.75 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 19.92 | 20.17 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 93.54 | 121.01 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 2.39 | 2.43 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 3.06 | 6.53 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 21.28 | 21.86 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 66.46 | 71.74 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 957.73 | 1.61 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 836.63 | 2.51 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 10224.78 | 48.04 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 148703.49 | 1035.94 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 4.86 | 19.02 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 7.16 | 9.43 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 37.09 | 55.74 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 89.18 | 97.45 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.11 | 0.13 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.17 | 0.42 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.28 | 0.35 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 1928.45 | 1997.01 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.11 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.12 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.29 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 1479.65 | 1571.83 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.24 | 0.27 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 1.58 | 1.70 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 2.74 | 3.24 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 4.04 | 5.28 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 2.41 | 2.51 | 100% | 7.00 | -23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 2.65 | 6.94 | 100% | 33.00 | +3.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 198.51 | 237.50 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | no | 1680.84 | 1739.82 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 235.89 | 1.84 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 204.34 | 2.09 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 1029.75 | 6.40 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 2685.39 | 49.23 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 4.19 | 6.83 | 100% | 497.00 | +483.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 4.26 | 7.14 | 100% | 14.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 6.32 | 9.28 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 34.21 | 72.57 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.09 | 0.10 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.11 | 0.15 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.39 | 0.48 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 9.32 | 17.01 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 0.59 | 0.66 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 0.80 | 0.88 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 1.30 | 2.87 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 1.43 | 1.96 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.79 | 0.83 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 3.22 | 4.33 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 3.45 | 3.80 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 54.57 | 70.41 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.66 | 0.68 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261204T060316Z.json) | yes | 1.93 | 1.95 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261204T060316Z.json) | yes | 23.56 | 27.56 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261204T060316Z.json) | yes | 146.65 | 182.06 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | no | 100.46 | 0.16 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.57 | 0.68 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.09 | 0.09 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.11 | 0.12 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.10 | 0.11 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.12 | 0.18 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 0.11 | 0.11 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 1241.66 | 16.58 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 6.36 | 8.27 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 39.59 | 42.42 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261204T060316Z.json) | yes | 3.79 | 3.96 | 100% | 75.00 | 0.00 | pass |
