# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261230T060301Z.json`

- Generated at: 20261230T060301Z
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
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 6 | 2493.31 | 3.42 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | no | 8 | 5200.76 | 5.91 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 6 | 39916.35 | 76.71 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 6 | 177888.80 | 225.39 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 414.99 | 4.33 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 742.37 | 7.71 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 6517.10 | 73.51 | 5 | 25 | 80% | 1 |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 5182.30 | 103.19 | 5 | 25 | 100% | 0 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 1.63 | 1.95 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 3.16 | 7.58 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 11.27 | 13.17 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 105.39 | 239.35 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.22 | 0.25 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 1.73 | 3.24 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 3.82 | 6.91 | 100% | 7911.00 | +3892.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 133.52 | 134.79 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.15 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.39 | 0.57 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 0.65 | 0.70 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 2.93 | 2.94 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 3.51 | 3.78 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 15.05 | 16.85 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 23.71 | 26.19 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 460.43 | 570.44 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 4.62 | 4.66 | 100% | 273.00 | -10.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 4.92 | 6.95 | 100% | 1500.00 | +1217.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 42.14 | 46.03 | 100% | 283.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 124.46 | 126.51 | 100% | 5639.00 | +5356.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7911.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (1500.00, 273.00, 283.00, 5639.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 148.00 | 1.51 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 172.61 | 1.66 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 1086.09 | 10.88 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 5338.79 | 118.05 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 3.74 | 6.06 | 100% | 262.00 | +252.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 3.78 | 6.28 | 100% | 15.00 | +5.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 4.17 | 6.70 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 117.65 | 314.41 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.13 | 0.17 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.43 | 0.77 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.52 | 0.57 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 116.62 | 117.88 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.10 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.36 | 0.44 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 0.67 | 0.71 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 1.18 | 1.23 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 2.87 | 3.10 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 19.35 | 20.43 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 174.96 | 206.84 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 1.46 | 1.49 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 2.07 | 3.11 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 29.99 | 34.63 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 180.33 | 183.06 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 617.04 | 6.13 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 559.01 | 7.01 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 5360.98 | 94.41 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 17433.59 | 216.02 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 3.57 | 8.11 | 100% | 16.00 | -258.20 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 13.80 | 17.20 | 100% | 1000.00 | +725.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 44.85 | 65.43 | 100% | 6.00 | -268.20 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 56.48 | 189.48 | 100% | 274.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.23 | 0.26 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.61 | 0.69 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 2.03 | 3.21 | 100% | 2764.00 | +2414.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 140.57 | 142.05 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.18 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.34 | 0.44 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.67 | 2.34 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 0.72 | 0.76 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 13.16 | 14.74 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 25.57 | 47.44 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 151.30 | 156.38 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 1013.07 | 3421.82 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 3.23 | 7.75 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 3.27 | 3.34 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 9.62 | 11.56 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 134.60 | 137.18 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 274.20, 6.00).
- dataframe groupby hover: result differences detected (2764.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 277.15 | 2.12 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 452.21 | 4.01 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 2882.34 | 40.93 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 4852.84 | 74.62 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 2.71 | 6.86 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 3.74 | 6.51 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 15.86 | 21.41 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 100.83 | 246.14 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.22 | 0.25 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 1.84 | 3.49 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 3.24 | 5.16 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 219.17 | 222.47 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.14 | 0.14 | 100% | 2.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.37 | 0.41 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 0.83 | 0.96 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 2.93 | 2.94 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 1.33 | 2.38 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 4.03 | 4.57 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 26.84 | 27.22 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 107.38 | 138.00 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 3.50 | 3.92 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 8.83 | 18.63 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 25.43 | 25.49 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 79.20 | 89.36 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 763.05 | 3.62 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 1156.85 | 3.84 | 5 | 25 | 80% | 0 |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 12188.92 | 82.07 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 152392.91 | 930.27 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 5.85 | 22.83 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 8.87 | 10.73 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 42.47 | 63.43 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 100.21 | 106.82 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.17 | 0.20 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.21 | 0.48 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.46 | 0.53 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 1784.74 | 1839.85 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.14 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.14 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.44 | 0.55 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 1225.44 | 1275.80 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 2.18 | 2.43 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 4.75 | 5.50 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 5.09 | 6.71 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 7.40 | 13.39 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 4.18 | 4.21 | 100% | 7.00 | -23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 5.61 | 7.68 | 100% | 33.00 | +3.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 361.90 | 375.82 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | no | 1538.80 | 1624.50 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 261.65 | 2.14 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 248.47 | 2.66 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 1143.10 | 7.19 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 3426.18 | 61.47 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 4.73 | 7.89 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 5.46 | 8.88 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 7.54 | 11.36 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 42.89 | 73.26 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 0.14 | 0.15 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.15 | 0.18 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.44 | 0.51 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 8.22 | 11.53 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 0.64 | 0.71 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 1.06 | 1.12 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 1.32 | 1.92 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 4.67 | 9.81 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.92 | 0.96 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 3.52 | 4.72 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 4.25 | 4.70 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 66.33 | 67.97 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.78 | 0.84 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261230T060301Z.json) | yes | 2.39 | 2.45 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261230T060301Z.json) | yes | 26.62 | 31.10 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261230T060301Z.json) | yes | 185.22 | 219.54 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | no | 124.92 | 0.28 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.93 | 1.26 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.18 | 0.20 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.21 | 0.25 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.20 | 0.20 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.21 | 0.31 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 0.20 | 0.23 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 1755.76 | 36.25 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 6.33 | 6.59 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 45.47 | 74.77 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261230T060301Z.json) | yes | 56.95 | 68.36 | 100% | 75.00 | 0.00 | pass |
