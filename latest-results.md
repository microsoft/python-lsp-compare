# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261207T060526Z.json`

- Generated at: 20261207T060526Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.2.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.2.0/ty-x86_64-unknown-linux-gnu/ty |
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
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 6 | 3071.03 | 3.75 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | no | 8 | 5835.66 | 5.63 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 6 | 38781.17 | 75.63 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 6 | 257110.99 | 358.63 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 373.15 | 3.72 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 679.38 | 5.85 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 4959.69 | 88.01 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 7540.60 | 104.97 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 1.76 | 1.96 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 4.61 | 6.57 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 7.89 | 13.49 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 190.06 | 386.27 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.28 | 0.31 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 1.26 | 1.81 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 2.19 | 2.56 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 171.11 | 172.64 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.19 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.20 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.40 | 0.46 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 1.02 | 1.04 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 4.24 | 4.40 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 12.25 | 14.17 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 17.57 | 36.70 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 393.45 | 530.68 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 4.11 | 4.14 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 4.66 | 6.48 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 37.05 | 45.43 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 158.41 | 159.78 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 212.42 | 1.95 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 215.10 | 2.28 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 1465.04 | 14.10 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 7312.42 | 162.92 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 3.74 | 7.06 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 4.27 | 7.27 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 4.60 | 7.29 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 185.62 | 489.94 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.18 | 0.19 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.53 | 0.59 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 2.39 | 7.41 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 148.57 | 149.44 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.16 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.19 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.39 | 0.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 1.11 | 1.21 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 3.00 | 5.39 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 3.33 | 3.44 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 26.02 | 28.70 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 242.49 | 277.56 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 1.81 | 1.85 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 2.08 | 4.33 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 38.98 | 44.80 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 236.79 | 240.97 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 623.82 | 6.99 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 694.34 | 7.47 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 7477.89 | 141.81 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 11131.44 | 180.78 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 2.21 | 7.01 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 17.70 | 21.60 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 78.84 | 262.17 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 128.08 | 347.21 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.24 | 0.28 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.76 | 0.86 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 3.04 | 4.92 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 180.08 | 181.98 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.46 | 0.49 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.64 | 1.73 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 1.08 | 1.12 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 15.67 | 16.52 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 22.05 | 27.67 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 227.51 | 252.11 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 812.51 | 1296.79 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 3.58 | 3.60 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 7.01 | 11.26 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 11.32 | 14.43 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 172.30 | 174.53 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 447.97 | 1.58 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 342.43 | 2.62 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 3845.28 | 53.10 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 6950.58 | 95.85 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 3.20 | 8.10 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 3.72 | 7.67 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 18.55 | 25.17 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 103.55 | 204.57 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.34 | 0.35 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 1.19 | 1.23 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 1.59 | 1.85 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 301.39 | 302.80 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.18 | 0.20 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.33 | 0.35 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.40 | 0.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 1.09 | 1.13 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 2.10 | 4.27 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 4.88 | 5.39 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 37.34 | 37.91 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 140.88 | 176.81 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.55 | 0.57 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 4.49 | 4.81 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 35.86 | 36.10 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 104.07 | 114.71 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 1388.64 | 3.53 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 1157.22 | 3.76 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 15848.98 | 108.73 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 223281.23 | 1551.56 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 6.46 | 25.14 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 10.21 | 12.77 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 48.89 | 80.17 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 140.00 | 156.25 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.20 | 0.24 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.29 | 0.63 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.49 | 0.56 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 2897.06 | 2932.42 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.20 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.21 | 0.22 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.45 | 0.55 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 2124.81 | 2181.96 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 2.48 | 2.59 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 4.27 | 4.90 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 6.42 | 7.35 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 9.86 | 16.48 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.83 | 1.65 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 3.93 | 3.99 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 487.38 | 508.63 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | no | 2593.43 | 2642.27 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 323.71 | 2.57 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 291.47 | 2.99 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 1530.74 | 9.05 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 4548.26 | 94.67 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 5.15 | 9.62 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 6.15 | 9.60 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 7.37 | 12.73 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 63.58 | 105.00 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 0.18 | 0.20 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.20 | 0.21 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.50 | 0.59 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 98.27 | 192.58 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 0.73 | 0.87 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.88 | 1.96 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 1.26 | 1.34 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 3.96 | 4.67 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 2.01 | 4.48 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 4.44 | 4.61 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 4.72 | 5.48 | 100% | 205.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 86.95 | 90.63 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 2.36 | 4.10 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261207T060526Z.json) | yes | 2.92 | 2.94 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261207T060526Z.json) | yes | 34.17 | 42.65 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261207T060526Z.json) | yes | 220.59 | 222.79 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | no | 142.18 | 0.29 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.91 | 0.98 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.17 | 0.20 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.21 | 0.23 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.19 | 0.21 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.22 | 0.29 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 0.20 | 0.23 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 2014.85 | 38.15 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 48.03 | 76.61 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 59.48 | 60.58 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261207T060526Z.json) | yes | 6.94 | 7.04 | 100% | 75.00 | 0.00 | pass |
