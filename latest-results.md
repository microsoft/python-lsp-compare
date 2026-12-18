# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261218T060257Z.json`

- Generated at: 20261218T060257Z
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
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 6 | 1869.64 | 2.42 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | no | 8 | 4516.70 | 6.04 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 6 | 24693.25 | 36.14 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 6 | 173550.27 | 246.92 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 241.85 | 2.21 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 456.09 | 3.79 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 2671.56 | 40.91 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 4984.66 | 70.48 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.08 | 2.58 | 100% | 250.00 | +49.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 1.29 | 1.55 | 100% | 223.00 | +22.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 3.40 | 5.50 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 106.26 | 197.03 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.12 | 0.14 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 1.02 | 1.29 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.14 | 1.23 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 129.02 | 132.96 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.09 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.32 | 0.44 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 0.62 | 0.66 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 2.45 | 2.72 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 7.42 | 9.98 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 14.45 | 36.62 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 180.88 | 274.56 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 2.11 | 2.16 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 2.19 | 3.33 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 18.94 | 20.19 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 114.06 | 116.07 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 119.40 | 0.77 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 151.77 | 1.27 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 989.52 | 10.10 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 4975.30 | 109.85 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.67 | 2.19 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 3.04 | 5.19 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 3.41 | 5.40 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 111.33 | 298.45 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.13 | 0.23 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.13 | 0.16 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.36 | 0.42 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 109.90 | 113.58 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.09 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.20 | 0.25 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 0.65 | 0.71 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.83 | 4.23 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 2.16 | 2.59 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 18.72 | 20.14 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 164.56 | 220.72 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.94 | 0.97 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.14 | 2.36 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 27.78 | 32.38 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 162.82 | 169.97 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 336.23 | 3.14 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 473.96 | 4.89 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 5898.64 | 46.88 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 5210.31 | 88.87 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 2.78 | 4.10 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 10.60 | 13.36 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 36.36 | 51.83 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 60.44 | 201.60 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.12 | 0.16 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.46 | 0.54 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.21 | 1.48 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 127.00 | 130.06 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.12 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.24 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 0.61 | 0.67 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 9.03 | 14.10 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 11.74 | 12.06 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 158.78 | 164.35 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 166.83 | 196.70 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 1.91 | 2.18 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 2.57 | 6.03 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 6.41 | 8.68 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 121.63 | 125.58 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 217.95 | 1.51 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 314.78 | 1.66 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 2691.10 | 38.47 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 4459.67 | 59.81 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.65 | 5.96 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 2.12 | 5.80 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 13.87 | 15.97 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 49.73 | 108.95 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.16 | 0.17 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.67 | 0.69 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 2.15 | 4.04 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 200.63 | 222.95 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.09 | 0.11 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.15 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.30 | 0.38 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 0.63 | 0.71 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 3.13 | 4.46 | 100% | 23.00 | -15.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 4.53 | 5.99 | 100% | 40.00 | +2.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 24.33 | 24.59 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 101.32 | 125.63 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.28 | 4.06 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 2.03 | 2.09 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 23.72 | 24.98 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 74.72 | 82.70 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 911.58 | 1.84 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 591.56 | 2.71 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 11438.80 | 74.42 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 150628.86 | 1084.37 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 6.97 | 8.69 | 100% | 788.00 | +665.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 6.98 | 16.23 | 100% | 15.00 | -108.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 45.78 | 71.97 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 83.41 | 87.25 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.11 | 0.13 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.27 | 0.65 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.30 | 0.35 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 2062.94 | 2191.20 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.11 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.28 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.40 | 2.94 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 1532.40 | 1721.67 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.31 | 0.32 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 1.99 | 2.28 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 3.43 | 4.22 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 4.87 | 8.17 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.25 | 0.27 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 2.93 | 3.01 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 320.89 | 386.89 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | no | 1741.10 | 1767.52 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 192.56 | 1.95 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 287.78 | 3.87 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 1003.63 | 6.04 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 3291.47 | 68.13 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 3.83 | 6.11 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 3.95 | 6.44 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 13.46 | 29.19 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 70.19 | 149.24 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.09 | 0.11 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.14 | 0.19 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.34 | 0.41 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 48.70 | 132.34 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 0.50 | 0.62 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.53 | 1.21 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 0.83 | 0.96 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 2.62 | 4.88 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 3.05 | 3.70 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 3.28 | 3.92 | 100% | 225.00 | +20.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 4.11 | 12.25 | 100% | 57.00 | -148.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 58.96 | 60.96 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1.13 | 2.14 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261218T060257Z.json) | yes | 1.61 | 1.64 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261218T060257Z.json) | yes | 22.46 | 26.53 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261218T060257Z.json) | yes | 160.19 | 163.78 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | no | 96.80 | 0.16 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.53 | 0.63 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.09 | 0.10 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.12 | 0.13 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.11 | 0.13 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.12 | 0.17 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 0.13 | 0.15 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 1994.04 | 57.05 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 12.05 | 15.83 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 109.29 | 114.48 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261218T060257Z.json) | yes | 49.81 | 65.58 | 100% | 75.00 | 0.00 | pass |
