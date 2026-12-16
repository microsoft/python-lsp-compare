# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261216T060258Z.json`

- Generated at: 20261216T060258Z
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
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 6 | 2297.80 | 2.87 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | no | 8 | 4551.71 | 5.62 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 6 | 26788.79 | 39.12 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 6 | 182563.87 | 254.29 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 282.64 | 2.87 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 434.95 | 4.08 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 2800.41 | 40.79 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 5279.52 | 55.48 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 1.23 | 1.51 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 1.46 | 4.07 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 3.80 | 6.22 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 41.62 | 51.10 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.16 | 0.19 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.92 | 1.38 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 1.00 | 1.26 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 120.41 | 122.29 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.30 | 0.33 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 0.60 | 0.66 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 2.79 | 3.14 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 10.22 | 11.38 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 15.70 | 38.27 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 179.80 | 284.47 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 2.14 | 3.13 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 2.66 | 2.99 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 19.12 | 21.13 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 111.99 | 115.14 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 127.96 | 0.95 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 156.51 | 1.49 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 1053.27 | 10.52 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 5053.51 | 111.54 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 1.97 | 2.72 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 3.54 | 5.87 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 3.75 | 6.06 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 122.13 | 308.42 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.11 | 0.13 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.36 | 0.41 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.57 | 1.95 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 105.76 | 107.30 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.09 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.22 | 0.28 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 0.70 | 0.78 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 1.32 | 2.82 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 2.59 | 3.13 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 19.22 | 20.57 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 169.37 | 219.90 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.82 | 2.09 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 1.10 | 1.15 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 29.05 | 33.35 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 159.72 | 161.59 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 369.43 | 3.94 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 525.28 | 5.85 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 5918.82 | 52.05 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 5284.55 | 89.30 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 1.23 | 4.37 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 12.89 | 15.56 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 38.75 | 52.79 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 60.86 | 207.97 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.16 | 0.20 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.54 | 0.64 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 3.87 | 4.39 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 125.86 | 127.25 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.28 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 0.69 | 0.77 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 2.94 | 3.21 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 8.03 | 13.00 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 13.66 | 14.37 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 158.23 | 163.83 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 190.66 | 224.97 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 2.46 | 2.97 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 3.64 | 6.17 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 7.93 | 10.33 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 122.99 | 125.43 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 426.79 | 1.04 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 240.96 | 1.82 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 2817.37 | 38.11 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 4725.74 | 71.46 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 2.30 | 6.01 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 3.02 | 6.12 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 15.12 | 17.03 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 87.90 | 218.75 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.21 | 0.23 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.77 | 0.90 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 1.81 | 2.57 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 216.40 | 235.24 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.10 | 0.11 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.18 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.31 | 0.38 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 0.85 | 0.98 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.88 | 0.96 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 3.94 | 5.22 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 25.98 | 27.02 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 103.83 | 129.94 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.34 | 0.38 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 2.53 | 2.56 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 26.17 | 27.42 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 69.47 | 83.05 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 912.50 | 1.23 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 867.01 | 2.87 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 13122.60 | 86.51 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 158729.29 | 1123.85 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 5.15 | 20.21 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 8.38 | 10.14 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 48.33 | 67.94 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 83.96 | 88.03 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.13 | 0.15 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.17 | 0.43 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.31 | 0.38 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 2148.29 | 2251.95 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.12 | 0.14 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.27 | 0.34 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 1548.94 | 1695.46 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.25 | 0.28 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 1.81 | 2.03 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 3.20 | 3.95 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 4.73 | 5.89 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.48 | 0.88 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 2.50 | 2.60 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 378.89 | 399.61 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | no | 1836.22 | 1940.80 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 225.40 | 2.35 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 293.38 | 3.79 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 1076.31 | 6.72 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 3491.26 | 74.12 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 4.14 | 6.11 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 4.70 | 7.09 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 10.86 | 14.80 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 62.81 | 143.81 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.10 | 0.11 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.14 | 0.16 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.38 | 0.51 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 72.63 | 115.77 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 0.52 | 0.62 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 0.89 | 1.08 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 2.60 | 3.59 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 3.38 | 4.17 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 3.24 | 4.08 | 100% | 205.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 4.16 | 13.21 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 4.17 | 4.98 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 62.15 | 63.69 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.39 | 0.44 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261216T060258Z.json) | yes | 1.88 | 1.97 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261216T060258Z.json) | yes | 25.33 | 28.53 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261216T060258Z.json) | yes | 170.39 | 178.50 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | no | 98.74 | 0.16 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.55 | 0.66 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.09 | 0.10 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.13 | 0.16 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.11 | 0.12 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.13 | 0.21 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 0.11 | 0.12 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 1887.96 | 51.34 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 35.38 | 65.60 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 95.87 | 116.16 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261216T060258Z.json) | yes | 22.77 | 42.98 | 100% | 75.00 | 0.00 | pass |
