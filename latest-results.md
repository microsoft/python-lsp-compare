# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261223T060304Z.json`

- Generated at: 20261223T060304Z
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
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 6 | 2733.65 | 3.56 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | no | 8 | 5607.21 | 5.21 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 6 | 37728.53 | 68.19 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 6 | 253952.69 | 352.93 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 348.77 | 3.31 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 653.31 | 5.87 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 4590.32 | 78.57 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 7407.88 | 102.81 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 1.72 | 1.95 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 1.73 | 3.93 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 6.05 | 11.03 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 175.60 | 275.88 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.22 | 0.25 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 1.07 | 1.30 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 2.40 | 3.10 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 172.57 | 174.72 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.19 | 0.22 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.40 | 0.46 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 1.05 | 1.11 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 4.66 | 5.01 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 10.76 | 12.43 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 20.71 | 38.29 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 352.48 | 460.34 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 3.68 | 3.78 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 4.30 | 4.43 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 32.87 | 35.07 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 160.15 | 161.60 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 179.90 | 1.79 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 213.54 | 1.85 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 1429.57 | 13.98 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 7185.62 | 159.73 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 4.08 | 7.09 | 100% | 262.00 | +252.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 4.18 | 6.34 | 100% | 15.00 | +5.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 5.21 | 7.39 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 173.59 | 483.79 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.18 | 0.21 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.40 | 0.93 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.50 | 0.56 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 149.74 | 150.88 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.16 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.21 | 0.23 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.39 | 0.42 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 1.03 | 1.05 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 1.88 | 3.70 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 3.19 | 3.53 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 25.17 | 26.96 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 239.03 | 267.56 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 1.63 | 1.67 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 2.30 | 3.55 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 38.61 | 44.43 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 235.25 | 236.73 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 516.32 | 6.64 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 664.98 | 6.81 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 7257.94 | 126.30 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 10646.57 | 150.31 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 2.72 | 6.86 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 16.17 | 20.48 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 57.65 | 72.97 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 86.91 | 292.76 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.19 | 0.22 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.62 | 0.70 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 4.36 | 5.38 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 181.94 | 183.07 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.15 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.39 | 0.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 1.09 | 1.14 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 4.12 | 5.94 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 14.37 | 15.36 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 14.97 | 28.96 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 213.75 | 216.45 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 653.58 | 1335.29 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 3.17 | 3.22 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 7.02 | 9.75 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 10.05 | 11.59 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 177.08 | 189.67 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 323.87 | 2.35 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 510.57 | 3.18 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 3772.27 | 51.12 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 6799.17 | 104.51 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 2.92 | 7.86 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 4.39 | 7.62 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 18.29 | 25.11 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 145.56 | 318.41 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.29 | 0.31 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 1.87 | 2.97 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 3.21 | 3.81 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 302.49 | 308.00 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.18 | 0.20 | 100% | 2.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.45 | 0.50 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 1.13 | 1.32 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 2.90 | 3.05 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 3.70 | 7.24 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 4.65 | 5.13 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 37.42 | 37.76 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 138.76 | 175.73 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 1.70 | 2.49 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 3.69 | 3.71 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 35.95 | 36.35 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 96.23 | 109.37 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 1377.90 | 2.96 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 900.72 | 4.11 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 15763.45 | 106.06 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 220871.55 | 1527.16 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 6.41 | 24.99 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 9.73 | 12.46 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 48.82 | 83.52 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 137.88 | 150.73 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.20 | 0.21 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.26 | 0.57 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.43 | 0.49 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 2869.00 | 2907.14 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.20 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.53 | 0.88 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.75 | 2.25 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 2088.67 | 2142.79 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 2.27 | 3.42 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 2.91 | 3.11 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 5.47 | 6.08 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 7.16 | 8.45 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 4.97 | 5.39 | 100% | 7.00 | -23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 5.10 | 12.37 | 100% | 33.00 | +3.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 473.36 | 498.32 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | no | 2537.34 | 2573.45 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 281.77 | 2.92 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 417.39 | 5.51 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 1526.35 | 9.12 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 4430.54 | 97.07 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 4.55 | 7.94 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 5.84 | 9.33 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 14.25 | 21.41 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 63.16 | 101.20 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 0.19 | 0.19 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.49 | 0.55 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 1.35 | 2.63 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 111.59 | 255.47 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 0.70 | 0.82 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 1.25 | 1.33 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 3.45 | 3.95 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 4.28 | 7.42 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 4.54 | 5.84 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 4.71 | 5.32 | 100% | 225.00 | +20.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 4.90 | 14.84 | 100% | 57.00 | -148.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 86.56 | 87.56 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261223T060304Z.json) | yes | 2.64 | 2.66 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 2.74 | 3.79 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261223T060304Z.json) | yes | 35.32 | 39.41 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261223T060304Z.json) | yes | 220.58 | 224.59 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | no | 141.92 | 0.29 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.94 | 0.98 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.19 | 0.21 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.20 | 0.22 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.19 | 0.21 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.20 | 0.25 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 0.19 | 0.20 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 1809.90 | 27.27 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 15.33 | 18.60 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 59.94 | 61.46 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261223T060304Z.json) | yes | 6.53 | 6.72 | 100% | 75.00 | 0.00 | pass |
