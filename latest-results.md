# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261220T060255Z.json`

- Generated at: 20261220T060255Z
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
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 6 | 2715.06 | 3.62 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | no | 8 | 5474.15 | 5.48 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 6 | 36814.55 | 72.42 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 6 | 192230.48 | 277.45 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 350.53 | 3.27 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 566.30 | 5.97 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 4628.33 | 83.55 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 6669.65 | 92.29 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 1.91 | 2.20 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 2.23 | 4.88 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 6.66 | 11.82 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 152.78 | 281.01 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.22 | 0.25 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 1.12 | 1.60 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 2.31 | 2.58 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 157.48 | 159.97 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.13 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.34 | 0.41 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 1.07 | 1.16 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 3.66 | 4.03 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 10.44 | 11.39 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 15.93 | 16.05 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 374.54 | 502.67 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 3.65 | 3.77 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 9.20 | 28.98 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 35.09 | 37.20 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 146.47 | 147.51 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 163.32 | 1.23 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 210.50 | 1.86 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 1377.93 | 13.72 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 6456.61 | 143.33 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 1.25 | 3.23 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 4.15 | 6.98 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 4.54 | 7.31 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 150.46 | 310.55 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.15 | 0.17 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.18 | 0.20 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.48 | 0.54 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 138.42 | 141.03 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.12 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.15 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.32 | 0.38 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 1.12 | 1.16 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 3.27 | 3.61 | 100% | 104.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 4.00 | 7.49 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 24.89 | 28.87 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 214.46 | 250.02 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.56 | 0.59 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 1.63 | 1.66 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 38.36 | 44.61 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 212.20 | 213.51 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 481.32 | 4.84 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 657.99 | 6.97 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 6756.72 | 118.49 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 10572.93 | 172.60 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 3.92 | 6.72 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 15.88 | 19.51 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 50.82 | 65.32 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 74.11 | 246.47 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.18 | 0.22 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.80 | 0.88 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 2.09 | 2.42 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 169.39 | 172.09 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.13 | 0.14 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.14 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.33 | 0.41 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 1.09 | 1.21 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 15.57 | 15.99 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 15.61 | 20.24 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 209.75 | 212.99 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 776.62 | 1222.06 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 2.43 | 8.19 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 3.06 | 3.18 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 11.16 | 14.92 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 161.37 | 163.23 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 317.01 | 2.32 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 483.86 | 3.52 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 3601.61 | 50.44 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 6130.81 | 93.57 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 2.99 | 7.75 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 5.09 | 7.72 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 18.52 | 20.73 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 130.05 | 267.22 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.25 | 0.29 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 1.73 | 1.95 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 2.65 | 2.70 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 269.26 | 274.06 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.15 | 0.15 | 100% | 2.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.44 | 0.54 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 1.17 | 2.73 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 1.19 | 1.39 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 4.54 | 5.39 | 100% | 23.00 | -15.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 6.58 | 10.79 | 100% | 40.00 | +2.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 34.10 | 34.70 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 135.39 | 170.90 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 2.11 | 3.44 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 3.68 | 3.72 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 33.26 | 34.09 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 96.14 | 111.35 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 1253.90 | 2.11 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 894.94 | 4.39 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 15174.87 | 104.79 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 162226.79 | 1131.92 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 7.01 | 17.51 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 9.83 | 11.83 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 49.63 | 76.19 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 127.57 | 139.20 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.18 | 0.20 | 100% | 7.00 | -27.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.46 | 0.55 | 100% | 34.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.74 | 1.56 | 100% | 48.00 | +14.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 2116.91 | 2124.15 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.19 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.30 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.56 | 0.89 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 1515.19 | 1547.77 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.53 | 0.57 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 2.39 | 2.53 | 0% | 0.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 5.97 | 6.63 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 6.61 | 9.54 | 100% | 23.00 | +23.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 1.94 | 5.37 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 5.14 | 5.30 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 467.35 | 488.28 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | no | 1897.56 | 1964.36 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 284.07 | 2.92 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 451.03 | 5.60 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 1458.88 | 9.42 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 3989.90 | 85.09 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 5.77 | 9.21 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 6.21 | 9.14 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 16.34 | 25.44 | 100% | 276.20 | +262.20 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 61.15 | 94.51 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 0.16 | 0.21 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.60 | 0.70 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 2.92 | 4.86 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 84.46 | 155.17 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.44 | 0.50 | 100% | 2.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 0.83 | 0.93 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 1.32 | 1.49 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 2.94 | 3.81 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 2.51 | 3.52 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 4.34 | 4.76 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 4.65 | 5.86 | 100% | 205.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 76.40 | 78.22 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261220T060255Z.json) | yes | 2.56 | 2.60 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 5.81 | 16.54 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261220T060255Z.json) | yes | 35.26 | 41.11 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261220T060255Z.json) | yes | 200.53 | 202.02 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.20, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | no | 134.26 | 0.35 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 1.31 | 2.49 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.20 | 0.22 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.25 | 0.30 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.20 | 0.22 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.24 | 0.31 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 0.22 | 0.24 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 1940.16 | 35.14 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 14.18 | 28.40 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 83.46 | 130.48 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261220T060255Z.json) | yes | 7.79 | 13.11 | 100% | 75.00 | 0.00 | pass |
