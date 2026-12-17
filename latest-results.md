# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261217T060254Z.json`

- Generated at: 20261217T060254Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.4.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.4.0/ty-x86_64-unknown-linux-gnu/ty |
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
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 6 | 2441.30 | 2.87 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | no | 8 | 5015.17 | 5.94 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 6 | 27877.02 | 43.36 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 6 | 192268.47 | 274.73 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 295.82 | 2.71 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 498.49 | 4.61 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 3618.26 | 59.94 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 5794.13 | 79.81 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 1.48 | 1.71 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 4.17 | 5.23 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 5.37 | 8.66 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 123.94 | 266.37 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.20 | 0.22 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.98 | 1.29 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 1.43 | 1.53 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 142.05 | 143.79 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.12 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.13 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.34 | 0.39 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 0.74 | 0.76 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 3.04 | 3.16 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 8.71 | 10.41 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 14.58 | 34.82 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 267.23 | 396.66 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 2.74 | 3.69 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 3.03 | 3.05 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 25.77 | 31.75 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 129.28 | 131.89 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 148.28 | 1.39 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 169.35 | 1.51 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 1150.56 | 10.66 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 5503.86 | 122.52 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 3.15 | 5.93 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 3.36 | 5.95 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 3.62 | 5.94 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 125.04 | 279.19 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.13 | 0.14 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.17 | 0.21 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.43 | 0.47 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 121.55 | 124.81 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.10 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.31 | 0.39 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.40 | 0.85 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 0.75 | 0.77 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 1.48 | 2.80 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 2.59 | 2.78 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 18.91 | 20.01 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 181.14 | 212.43 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 1.35 | 1.38 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 1.79 | 2.76 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 30.03 | 34.30 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 184.12 | 185.87 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 416.21 | 5.13 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 559.06 | 5.78 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 6310.36 | 54.34 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 5631.21 | 98.99 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 1.56 | 4.65 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 13.64 | 16.86 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 42.08 | 57.97 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 60.34 | 203.83 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.17 | 0.19 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.50 | 0.56 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 2.02 | 3.55 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 146.20 | 150.38 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.30 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 0.76 | 0.82 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 3.14 | 3.69 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 11.87 | 15.74 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 12.33 | 13.81 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 165.81 | 168.11 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 203.52 | 231.10 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 2.68 | 2.69 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 7.06 | 8.14 | 100% | 4292.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 7.07 | 8.28 | 100% | 943.00 | -3349.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 140.08 | 143.12 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 263.44 | 1.92 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 417.32 | 3.18 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 2866.90 | 39.08 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 5171.30 | 70.02 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 2.47 | 6.74 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 2.96 | 5.91 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 14.90 | 17.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 64.20 | 131.28 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.26 | 0.28 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 1.57 | 1.81 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 2.55 | 3.45 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 231.12 | 238.78 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.13 | 0.14 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.22 | 0.23 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.32 | 0.40 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 0.90 | 1.08 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 2.68 | 4.02 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 3.69 | 4.27 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 26.77 | 28.11 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 103.15 | 130.77 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 3.07 | 3.13 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 7.51 | 15.81 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 27.13 | 27.76 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 75.48 | 87.14 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 1103.51 | 1.95 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 919.99 | 2.94 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 12748.47 | 89.52 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 166675.21 | 1215.00 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 5.53 | 21.62 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 8.09 | 10.48 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 47.95 | 68.30 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 99.84 | 108.14 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.14 | 0.16 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.20 | 0.44 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.37 | 0.42 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 2270.40 | 2355.56 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.13 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.15 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.33 | 0.38 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 1699.96 | 1774.08 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 2.02 | 2.18 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 2.97 | 8.18 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 3.27 | 3.49 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 6.09 | 10.25 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.89 | 1.84 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 3.08 | 3.09 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 392.85 | 425.42 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | no | 2002.80 | 2043.20 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 233.64 | 2.37 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 275.87 | 2.48 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 1182.47 | 6.63 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 3492.76 | 62.03 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 4.23 | 6.92 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 4.91 | 7.90 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 5.70 | 8.79 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 48.37 | 84.21 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 0.12 | 0.13 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.19 | 0.20 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.39 | 0.45 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 10.91 | 15.52 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 0.56 | 0.65 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 1.03 | 1.17 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 1.18 | 3.24 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 5.49 | 10.98 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 3.28 | 4.02 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 3.55 | 3.71 | 100% | 225.00 | +20.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 4.17 | 9.98 | 100% | 57.00 | -148.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 68.47 | 79.96 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 1.18 | 2.52 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261217T060254Z.json) | yes | 2.26 | 2.29 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261217T060254Z.json) | yes | 24.68 | 28.42 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261217T060254Z.json) | yes | 176.90 | 181.74 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | no | 204.51 | 0.22 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.72 | 0.83 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.11 | 0.13 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.16 | 0.17 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.14 | 0.18 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.15 | 0.22 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 0.14 | 0.16 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 1950.98 | 49.39 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 24.40 | 39.35 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 77.91 | 112.94 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261217T060254Z.json) | yes | 45.87 | 49.06 | 100% | 75.00 | 0.00 | pass |
