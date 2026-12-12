# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261212T060339Z.json`

- Generated at: 20261212T060339Z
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
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 6 | 2458.24 | 2.92 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | no | 8 | 4466.88 | 3.78 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 6 | 27702.84 | 42.25 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 6 | 185452.10 | 271.81 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 303.99 | 3.01 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 522.17 | 4.54 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 3273.37 | 50.39 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 5747.76 | 80.26 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 1.47 | 1.71 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 3.51 | 4.55 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 4.33 | 6.94 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 129.82 | 297.66 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.21 | 0.21 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 1.00 | 1.28 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1.44 | 1.58 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 137.06 | 138.84 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.12 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.13 | 0.14 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.35 | 0.41 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 0.71 | 0.75 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 2.93 | 3.12 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 10.15 | 12.88 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 15.26 | 35.48 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 223.84 | 333.34 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 2.38 | 3.44 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 3.08 | 3.21 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 22.43 | 24.44 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 130.78 | 134.71 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 169.13 | 1.52 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 153.15 | 1.58 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 1121.73 | 10.85 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 5659.76 | 127.08 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 2.09 | 3.60 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 3.38 | 5.96 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 4.07 | 6.32 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 140.84 | 292.51 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.13 | 0.14 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.44 | 0.51 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1.19 | 4.17 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 124.07 | 125.45 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.10 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.15 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.27 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 0.84 | 0.94 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 2.64 | 2.92 | 100% | 104.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 2.75 | 4.62 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 19.55 | 20.97 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 180.68 | 216.23 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 1.33 | 1.36 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1.74 | 2.75 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 29.92 | 34.60 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 188.94 | 199.67 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 431.09 | 4.66 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 561.26 | 5.78 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 6316.47 | 54.65 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 5845.10 | 109.48 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1.65 | 4.69 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 13.53 | 16.90 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 58.58 | 196.00 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 88.93 | 233.32 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.15 | 0.18 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.49 | 0.53 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 3.31 | 5.32 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 145.21 | 146.40 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.33 | 0.39 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 0.75 | 0.78 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 2.92 | 2.99 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 9.13 | 13.84 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 12.45 | 13.49 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 172.63 | 175.56 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 205.96 | 233.11 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 2.66 | 2.68 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 6.29 | 7.18 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 7.89 | 9.11 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 139.90 | 141.00 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 370.31 | 1.87 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 267.34 | 1.92 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 2898.51 | 38.71 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 5180.49 | 71.83 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1.65 | 5.35 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 2.50 | 6.80 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 15.05 | 22.04 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 63.22 | 131.19 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.26 | 0.28 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 1.13 | 1.46 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1.23 | 2.12 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 238.75 | 248.51 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.13 | 0.13 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.19 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.32 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 0.78 | 0.80 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1.28 | 2.10 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 3.65 | 4.18 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 28.78 | 29.27 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 105.41 | 133.26 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 3.08 | 3.10 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 4.98 | 13.48 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 27.64 | 28.72 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 71.66 | 82.34 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 923.56 | 2.95 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1131.42 | 3.13 | 5 | 25 | 80% | 0 |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 12920.70 | 91.78 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 159552.19 | 1180.37 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 5.56 | 21.68 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 8.10 | 10.55 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 50.49 | 75.01 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 98.72 | 107.56 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.14 | 0.18 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.23 | 0.51 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.43 | 0.52 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 2213.42 | 2287.91 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.13 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.16 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.40 | 0.49 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 1621.85 | 1667.76 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 1.92 | 2.03 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 3.32 | 3.56 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 6.80 | 10.87 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 9.32 | 22.06 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.39 | 0.41 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 3.06 | 3.11 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 400.80 | 423.24 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | no | 1965.91 | 1995.33 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 232.96 | 2.36 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 293.85 | 2.83 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 1172.07 | 7.09 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 3466.81 | 61.81 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 3.81 | 6.81 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 4.83 | 7.80 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 10.55 | 15.93 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 45.41 | 78.96 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.12 | 0.14 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.18 | 0.19 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.39 | 0.44 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 8.81 | 13.14 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 0.55 | 0.63 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 0.98 | 1.08 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1.76 | 4.08 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 4.88 | 10.20 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.90 | 0.96 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 3.61 | 3.85 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 3.80 | 4.40 | 100% | 205.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 63.13 | 64.97 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.77 | 0.78 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261212T060339Z.json) | yes | 2.25 | 2.27 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261212T060339Z.json) | yes | 26.90 | 30.77 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261212T060339Z.json) | yes | 186.83 | 225.99 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | no | 119.28 | 0.21 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.72 | 0.83 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.12 | 0.14 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.15 | 0.19 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.15 | 0.17 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.15 | 0.23 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 0.13 | 0.16 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 1445.60 | 20.09 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 11.60 | 17.44 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 43.65 | 44.88 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261212T060339Z.json) | yes | 5.00 | 5.23 | 100% | 75.00 | 0.00 | pass |
