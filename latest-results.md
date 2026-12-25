# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261225T060254Z.json`

- Generated at: 20261225T060254Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.5.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.5.0/ty-x86_64-unknown-linux-gnu/ty |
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
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 6 | 2261.88 | 2.90 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | no | 8 | 5230.77 | 6.16 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 6 | 28391.37 | 43.16 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 6 | 194617.37 | 276.06 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 281.69 | 2.54 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 532.05 | 4.30 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 3246.67 | 50.38 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 5661.01 | 79.07 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.22 | 2.74 | 100% | 250.00 | +49.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 1.42 | 1.63 | 100% | 223.00 | +22.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 4.12 | 6.39 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 123.53 | 233.05 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.15 | 0.16 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.90 | 1.30 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.42 | 1.52 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 138.79 | 142.28 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.13 | 0.14 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.31 | 0.37 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 0.76 | 0.80 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 3.11 | 3.33 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 8.32 | 10.05 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 15.69 | 36.92 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 224.39 | 325.62 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 2.68 | 2.72 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 3.06 | 3.50 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 22.15 | 24.79 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 129.16 | 131.85 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 164.67 | 1.48 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 157.98 | 1.67 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 1117.62 | 10.80 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 5482.01 | 122.38 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 2.89 | 8.34 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 3.39 | 5.98 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 3.72 | 6.05 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 125.26 | 332.11 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.13 | 0.15 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.41 | 0.46 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.15 | 2.70 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 121.21 | 124.22 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.29 | 0.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 0.79 | 0.82 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 2.40 | 3.40 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 2.51 | 2.75 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 19.37 | 21.67 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 177.23 | 212.71 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 1.24 | 1.28 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.80 | 2.77 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 30.22 | 35.14 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 187.41 | 190.21 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 472.38 | 4.59 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 550.25 | 5.68 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 6460.04 | 57.52 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 5928.93 | 104.83 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 3.81 | 6.82 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 13.22 | 17.01 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 45.12 | 59.95 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 67.46 | 231.73 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.14 | 0.17 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.48 | 0.52 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 3.26 | 4.52 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 156.44 | 171.50 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.28 | 0.33 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 0.74 | 0.78 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 2.27 | 2.92 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 9.48 | 13.98 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 12.63 | 13.58 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 177.35 | 181.69 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 210.55 | 239.35 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 2.30 | 2.32 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 4.16 | 7.25 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 8.85 | 12.47 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 144.49 | 146.16 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 353.17 | 1.09 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 260.12 | 1.77 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 2897.83 | 39.21 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 5278.10 | 72.67 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.80 | 5.65 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 2.53 | 6.87 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 15.49 | 17.34 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 65.62 | 133.84 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.20 | 0.21 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.86 | 0.89 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 1.59 | 1.82 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 237.07 | 241.57 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.12 | 0.12 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.22 | 0.25 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.34 | 0.39 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 0.82 | 0.94 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.06 | 1.13 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 3.29 | 3.94 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 29.97 | 30.43 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 104.34 | 132.36 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.53 | 2.78 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 2.73 | 2.76 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 29.87 | 30.59 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 74.30 | 83.91 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1137.72 | 2.86 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 776.46 | 3.57 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 13439.90 | 93.57 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 168878.55 | 1216.19 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 5.48 | 21.40 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 9.27 | 11.43 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 50.23 | 75.30 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 97.73 | 100.23 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.19 | 0.43 | 100% | 48.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.36 | 0.98 | 100% | 7.00 | -27.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.40 | 0.48 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 2296.68 | 2360.11 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.15 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.18 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.36 | 0.43 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 1677.69 | 1780.29 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 1.95 | 2.04 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 4.29 | 5.20 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 5.81 | 9.75 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 5.94 | 14.17 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 2.56 | 6.01 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 3.76 | 3.86 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 411.04 | 435.78 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | no | 2006.90 | 2050.70 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 228.69 | 2.37 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 334.96 | 4.33 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 1229.30 | 7.46 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 3388.75 | 61.21 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 3.99 | 7.53 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 4.88 | 7.70 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 10.65 | 19.30 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 44.69 | 76.42 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.13 | 0.15 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.34 | 0.84 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.38 | 0.43 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 7.86 | 10.84 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 0.61 | 0.72 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 0.97 | 1.04 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 2.27 | 2.92 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 6.72 | 12.31 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 3.83 | 4.32 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 3.92 | 4.85 | 100% | 205.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 6.67 | 13.65 | 100% | 57.00 | -148.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 63.66 | 66.50 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.72 | 2.57 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261225T060254Z.json) | yes | 2.06 | 2.09 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261225T060254Z.json) | yes | 28.40 | 33.34 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261225T060254Z.json) | yes | 183.10 | 213.54 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | no | 117.39 | 0.28 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 1.32 | 3.30 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.12 | 0.13 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.14 | 0.16 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.12 | 0.13 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.14 | 0.21 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 0.15 | 0.16 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 2125.12 | 52.07 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 68.11 | 84.94 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 77.30 | 117.17 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261225T060254Z.json) | yes | 10.81 | 17.38 | 100% | 75.00 | 0.00 | pass |
