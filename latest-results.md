# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261203T060522Z.json`

- Generated at: 20261203T060522Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.0.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.0.0/ty-x86_64-unknown-linux-gnu/ty |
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
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 6 | 2568.66 | 3.01 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | no | 8 | 5238.77 | 6.39 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 6 | 28168.68 | 43.08 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 6 | 186138.84 | 271.55 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 300.28 | 2.71 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 504.70 | 4.43 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 3418.37 | 55.13 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 5988.63 | 78.27 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 1.47 | 1.72 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 2.76 | 6.03 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 4.12 | 6.42 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 116.97 | 214.68 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.19 | 0.21 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 1.05 | 1.49 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 1.60 | 2.30 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 140.58 | 143.17 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.12 | 0.14 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.15 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.31 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 0.71 | 0.75 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 3.11 | 3.47 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 8.76 | 10.20 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 15.27 | 35.70 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 245.36 | 349.60 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 2.36 | 3.58 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 3.02 | 3.06 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 24.82 | 26.96 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 129.98 | 132.94 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 159.19 | 1.49 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 174.34 | 1.56 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 1118.81 | 10.37 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 5641.59 | 123.69 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.79 | 2.53 | 100% | 15.00 | +5.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 3.48 | 6.31 | 100% | 10.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 3.66 | 6.30 | 100% | 262.00 | +252.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 130.01 | 330.28 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.13 | 0.14 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.17 | 0.20 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.37 | 0.41 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 122.62 | 124.06 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.10 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.16 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 0.82 | 0.86 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.83 | 2.41 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 2.59 | 2.85 | 100% | 104.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 4.08 | 9.46 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 18.95 | 21.86 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 178.72 | 213.16 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 1.32 | 1.34 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 2.24 | 2.77 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 28.24 | 33.89 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 186.26 | 187.97 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 586.08 | 6.18 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 495.62 | 6.81 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 6700.20 | 56.97 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 5749.93 | 107.70 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 2.37 | 5.75 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 14.55 | 17.86 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 65.47 | 219.88 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 88.65 | 234.52 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.19 | 0.24 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.59 | 0.63 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 3.68 | 5.46 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 144.25 | 146.45 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.12 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.35 | 0.44 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 0.75 | 0.77 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 3.54 | 5.37 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 10.59 | 15.27 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 13.37 | 14.69 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 165.06 | 167.15 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 210.39 | 242.39 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 2.65 | 2.69 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 8.08 | 10.84 | 100% | 4292.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 13.88 | 35.26 | 100% | 943.00 | -3349.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 139.79 | 141.05 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 270.87 | 1.99 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 482.92 | 3.14 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 2894.21 | 39.37 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 5194.28 | 68.28 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 1.67 | 5.33 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 2.77 | 7.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 14.89 | 17.02 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 50.12 | 97.65 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.26 | 0.29 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 1.43 | 1.57 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 2.94 | 3.72 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 239.32 | 240.67 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.12 | 0.15 | 100% | 2.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.34 | 0.40 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.75 | 2.41 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 0.78 | 0.83 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 3.70 | 4.52 | 100% | 23.00 | -15.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 6.74 | 13.20 | 100% | 40.00 | +2.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 25.51 | 25.74 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 104.32 | 130.63 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 3.09 | 3.13 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 3.62 | 12.65 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 25.65 | 26.10 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 75.84 | 84.06 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 989.47 | 3.09 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 1139.42 | 3.10 | 5 | 25 | 80% | 0 |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 12852.47 | 89.59 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 160115.73 | 1189.70 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 5.62 | 21.89 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 8.98 | 11.68 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 48.84 | 75.30 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 102.51 | 114.99 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.14 | 0.16 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.21 | 0.44 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.35 | 0.45 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 2198.62 | 2264.46 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.15 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.15 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.35 | 0.42 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 1671.35 | 1725.14 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 1.89 | 1.98 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 3.20 | 3.43 | 100% | 23.00 | +23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 4.57 | 12.36 | 0% | 0.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 6.51 | 10.69 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 2.97 | 3.01 | 100% | 7.00 | -23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 4.96 | 9.64 | 100% | 33.00 | +3.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 391.91 | 406.70 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | no | 1974.11 | 2010.74 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 247.63 | 2.56 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 288.46 | 2.78 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 1184.64 | 7.06 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 3448.69 | 61.65 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 3.53 | 6.04 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 5.36 | 8.46 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 6.97 | 11.18 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 44.93 | 74.63 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.11 | 0.13 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.17 | 0.19 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.42 | 0.49 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 8.83 | 12.41 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 0.77 | 1.15 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 0.94 | 1.00 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 2.43 | 4.46 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 6.91 | 13.32 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 3.53 | 8.24 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 3.61 | 4.64 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 4.04 | 4.69 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 61.30 | 63.37 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.79 | 0.82 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261203T060522Z.json) | yes | 2.36 | 2.39 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261203T060522Z.json) | yes | 26.95 | 30.93 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261203T060522Z.json) | yes | 186.26 | 220.40 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | no | 147.37 | 0.21 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.67 | 0.75 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.12 | 0.13 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.14 | 0.15 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.17 | 0.21 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.15 | 0.21 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 0.13 | 0.14 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 2021.11 | 50.49 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 7.91 | 9.87 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 101.91 | 129.30 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261203T060522Z.json) | yes | 41.64 | 68.51 | 100% | 75.00 | 0.00 | pass |
