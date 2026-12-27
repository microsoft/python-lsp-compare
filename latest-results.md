# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261227T060239Z.json`

- Generated at: 20261227T060239Z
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
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | no | 8 | 4166.86 | 3.14 | 205 | 97% | 2 |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 6 | 2306.28 | 3.29 | 150 | 100% | 0 |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 6 | 29428.43 | 51.43 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 6 | 181151.21 | 226.36 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 458.68 | 2.93 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 306.17 | 2.99 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 3387.76 | 55.63 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 5469.48 | 75.34 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1.14 | 2.48 | 100% | 250.00 | +49.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 1.62 | 1.78 | 100% | 223.00 | +22.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 4.92 | 8.57 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 118.50 | 265.37 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.24 | 0.30 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 1.02 | 1.30 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1.65 | 2.08 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 132.21 | 132.70 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.09 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.18 | 0.22 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 0.36 | 0.42 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 0.85 | 0.97 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 3.57 | 3.96 | 0% | 0.00 | -168.00 | fail (10) |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 8.53 | 8.80 | 100% | 168.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 9.73 | 10.81 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 247.39 | 356.11 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 3.20 | 3.29 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 3.21 | 4.12 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 24.46 | 25.66 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 121.58 | 122.69 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 137.60 | 1.06 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 172.29 | 1.81 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 1139.38 | 12.06 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 5431.79 | 122.25 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 2.50 | 3.20 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 4.15 | 6.91 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 4.30 | 6.66 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 117.85 | 321.35 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.14 | 0.19 | 100% | 298.00 | +241.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.19 | 0.21 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 0.41 | 0.44 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 114.02 | 114.66 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.16 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 0.27 | 0.33 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 0.62 | 0.68 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 2.09 | 4.83 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 3.10 | 3.74 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 20.87 | 23.52 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 185.71 | 222.60 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.50 | 0.53 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 1.43 | 1.49 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 34.43 | 41.81 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 193.06 | 196.00 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 401.44 | 3.67 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 573.83 | 6.41 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 7322.87 | 88.22 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 5710.55 | 98.81 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1.38 | 3.96 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 14.11 | 17.19 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 45.27 | 63.81 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 62.36 | 207.89 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.19 | 0.25 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 0.70 | 0.82 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1.77 | 2.61 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 146.38 | 160.98 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.10 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.14 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 0.35 | 0.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 0.71 | 0.75 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 13.42 | 18.95 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 14.76 | 15.46 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 167.84 | 172.90 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 366.94 | 847.33 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1.67 | 5.41 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 2.85 | 2.99 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 10.74 | 13.26 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 133.86 | 134.46 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 337.13 | 1.01 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 273.71 | 2.14 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 3097.85 | 45.39 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 4924.95 | 74.46 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1.67 | 6.02 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 2.85 | 6.95 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 14.43 | 18.85 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 100.44 | 212.74 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.23 | 0.27 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 1.69 | 2.07 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1.78 | 2.74 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 215.67 | 217.48 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.14 | 0.14 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.20 | 0.24 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 0.79 | 0.92 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 1.18 | 3.08 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1.02 | 1.09 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 4.20 | 5.29 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 27.49 | 27.92 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 123.78 | 154.99 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.37 | 0.42 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 3.26 | 3.29 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 27.87 | 28.11 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 85.88 | 99.63 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1068.04 | 3.07 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 735.07 | 3.71 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 13301.82 | 99.83 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 156092.68 | 914.17 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 5.59 | 21.77 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 8.97 | 10.88 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 53.89 | 75.67 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 108.48 | 113.20 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.21 | 0.24 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.23 | 0.47 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 0.46 | 0.62 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 1684.15 | 1755.85 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.17 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.20 | 0.24 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 0.38 | 0.44 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 1202.88 | 1287.27 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.61 | 1.01 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 2.24 | 2.51 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 4.99 | 6.23 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 6.23 | 9.77 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 4.19 | 4.27 | 100% | 7.00 | -23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 8.74 | 15.60 | 100% | 33.00 | +3.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 438.20 | 453.78 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | no | 1573.12 | 1641.88 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 245.21 | 2.67 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 326.40 | 3.84 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 1178.76 | 7.47 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 3521.76 | 73.14 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 4.92 | 7.89 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 5.31 | 7.93 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 10.63 | 15.74 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 54.40 | 98.70 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 0.17 | 0.19 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 0.48 | 0.56 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 2.38 | 3.13 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 42.19 | 63.51 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.41 | 0.55 | 100% | 2.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 1.01 | 2.01 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 1.12 | 1.25 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 20.39 | 62.84 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 3.47 | 11.16 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 3.88 | 5.12 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 4.41 | 5.17 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 66.55 | 67.88 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 2.29 | 2.85 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261227T060239Z.json) | yes | 2.34 | 2.36 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261227T060239Z.json) | yes | 27.08 | 31.07 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261227T060239Z.json) | yes | 182.15 | 189.86 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | no | 116.15 | 0.27 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.79 | 0.87 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.20 | 0.25 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.22 | 0.29 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.20 | 0.22 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.20 | 0.30 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 0.20 | 0.30 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 1321.42 | 16.29 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 6.11 | 6.48 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 38.76 | 41.96 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261227T060239Z.json) | yes | 3.99 | 4.08 | 100% | 75.00 | 0.00 | pass |
