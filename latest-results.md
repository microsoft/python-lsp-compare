# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261226T060343Z.json`

- Generated at: 20261226T060343Z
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
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 6 | 2971.22 | 3.94 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | no | 8 | 6108.55 | 7.39 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 6 | 37382.23 | 71.26 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 6 | 237136.68 | 280.23 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 407.69 | 3.64 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 611.25 | 5.09 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 4294.14 | 70.05 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 7479.31 | 93.24 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 1.62 | 3.20 | 100% | 250.00 | +49.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 2.02 | 2.30 | 100% | 223.00 | +22.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 6.12 | 9.59 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 138.31 | 354.16 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.22 | 0.25 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 1.36 | 1.80 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2.04 | 2.10 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 167.94 | 169.30 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.14 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.22 | 0.29 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.42 | 0.53 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 0.90 | 0.98 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 4.37 | 4.79 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 12.02 | 13.36 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 17.43 | 35.85 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 307.07 | 433.04 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 3.81 | 4.03 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 4.16 | 5.35 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 35.28 | 44.39 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 154.70 | 156.25 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 195.80 | 1.91 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 221.83 | 2.24 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 1420.06 | 14.44 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 6879.78 | 149.28 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 1.08 | 3.34 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 5.07 | 8.18 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 5.59 | 8.25 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 143.58 | 375.32 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.20 | 0.26 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.62 | 0.70 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 1.38 | 2.85 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 145.73 | 146.89 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.15 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.23 | 0.38 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.43 | 0.54 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 0.86 | 0.88 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 3.65 | 5.66 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 3.90 | 4.41 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 26.86 | 31.27 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 229.75 | 281.48 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 1.88 | 2.13 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 3.21 | 3.93 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 38.70 | 44.82 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 226.46 | 227.71 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 506.30 | 5.17 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 708.42 | 7.51 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 6928.41 | 123.79 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 10636.97 | 168.78 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 3.51 | 8.73 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 16.62 | 20.65 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 54.34 | 75.78 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 77.90 | 258.50 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.19 | 0.25 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.92 | 1.10 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 3.97 | 5.73 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 173.53 | 176.81 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.15 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.38 | 0.67 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 1.14 | 1.27 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2.91 | 2.93 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 13.33 | 19.17 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 17.13 | 17.39 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 218.09 | 225.28 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 751.22 | 1179.02 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2.12 | 6.97 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 3.47 | 3.82 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 13.48 | 15.23 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 171.88 | 176.74 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 339.14 | 2.57 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 538.39 | 4.18 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 3708.16 | 52.76 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 7140.86 | 95.56 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2.65 | 7.26 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 3.30 | 8.53 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 7.43 | 15.62 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 127.69 | 251.37 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.26 | 0.28 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 1.28 | 1.43 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 3.64 | 4.63 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 280.37 | 289.42 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.14 | 0.16 | 100% | 2.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.42 | 0.51 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 0.97 | 1.01 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2.82 | 5.09 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 5.27 | 6.32 | 100% | 23.00 | -15.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 9.50 | 22.43 | 100% | 40.00 | +2.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 35.30 | 35.60 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 154.83 | 226.89 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2.27 | 7.28 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 3.90 | 4.08 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 33.48 | 35.23 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 99.85 | 112.09 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 1308.36 | 1.82 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 934.79 | 4.39 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 15826.06 | 112.21 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 204504.27 | 1129.14 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 7.75 | 19.42 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 10.70 | 13.13 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 56.52 | 85.82 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 127.11 | 131.39 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.23 | 0.36 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.27 | 0.62 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.44 | 0.60 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 2151.49 | 2232.49 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.21 | 0.24 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.22 | 0.25 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.49 | 0.65 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 1468.70 | 1554.73 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.42 | 0.49 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 2.89 | 3.38 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 5.65 | 6.42 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 8.50 | 12.54 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.45 | 0.50 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 5.16 | 5.29 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 495.09 | 524.52 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | no | 1895.53 | 1956.69 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 359.35 | 3.28 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 375.51 | 4.10 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 1496.85 | 9.34 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 4204.05 | 90.38 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 6.22 | 9.91 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 6.72 | 9.91 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 11.14 | 21.16 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 70.46 | 130.05 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 0.16 | 0.18 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.57 | 0.72 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.87 | 2.08 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 91.21 | 202.02 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 0.91 | 1.02 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 1.39 | 1.55 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2.41 | 2.90 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 3.77 | 5.08 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 3.49 | 4.55 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 5.00 | 6.27 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 5.24 | 5.67 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 78.18 | 82.49 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2.59 | 3.72 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261226T060343Z.json) | yes | 2.87 | 3.01 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261226T060343Z.json) | yes | 34.02 | 40.89 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261226T060343Z.json) | yes | 208.28 | 210.11 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | no | 145.33 | 0.28 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.92 | 1.00 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.17 | 0.18 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.21 | 0.22 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.18 | 0.19 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.22 | 0.30 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 0.22 | 0.27 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 2427.62 | 63.17 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 15.27 | 19.82 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 124.40 | 141.73 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261226T060343Z.json) | yes | 49.83 | 65.04 | 100% | 75.00 | 0.00 | pass |
