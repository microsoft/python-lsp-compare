# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261202T060425Z.json`

- Generated at: 20261202T060425Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.0.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.0.0/ty-x86_64-unknown-linux-gnu/ty |
| Pyrefly | 1.5.1 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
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
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 6 | 3151.73 | 3.87 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | no | 8 | 6500.32 | 6.49 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 6 | 38817.00 | 75.15 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 6 | 259883.63 | 357.89 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 376.98 | 4.00 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 771.07 | 5.76 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 4939.92 | 87.17 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 7405.11 | 105.80 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 1.73 | 1.93 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 2.21 | 5.67 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 5.67 | 8.41 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 187.65 | 373.79 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.28 | 0.30 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 1.03 | 1.30 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 2.77 | 3.96 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 172.91 | 174.71 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.18 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.39 | 0.44 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.44 | 0.86 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 1.02 | 1.07 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 4.84 | 5.17 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 13.53 | 15.41 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 19.55 | 40.83 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 393.59 | 558.13 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 3.85 | 5.08 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 4.29 | 4.44 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 35.18 | 38.95 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 162.60 | 165.10 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 216.35 | 1.99 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 215.01 | 2.44 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 1452.53 | 13.87 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 7451.61 | 166.05 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 4.00 | 5.71 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 4.49 | 7.32 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 4.79 | 8.17 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 188.93 | 542.86 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.19 | 0.21 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.52 | 0.59 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 1.46 | 2.92 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 152.81 | 158.13 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.17 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.19 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.35 | 0.39 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 1.05 | 1.08 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 3.06 | 5.55 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 3.30 | 3.49 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 25.64 | 27.04 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 249.76 | 285.73 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 1.77 | 1.80 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 3.46 | 4.32 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 38.07 | 45.64 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 237.67 | 243.03 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 572.56 | 6.34 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 700.86 | 7.53 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 7643.51 | 137.17 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 10946.89 | 176.52 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 1.92 | 6.45 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 17.33 | 21.28 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 78.68 | 256.20 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 85.89 | 184.39 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.22 | 0.25 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.67 | 0.83 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 5.26 | 5.89 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 184.81 | 187.27 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.16 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.46 | 0.69 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 1.03 | 1.08 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 3.31 | 4.47 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 16.41 | 16.88 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 18.54 | 31.84 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 239.32 | 257.49 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 790.18 | 1214.30 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 2.68 | 8.78 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 3.55 | 3.58 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 12.60 | 16.15 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 174.82 | 177.55 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 345.17 | 2.60 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 544.84 | 2.63 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 3802.03 | 52.02 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 6925.39 | 96.46 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 2.52 | 7.40 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 3.22 | 8.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 17.76 | 30.10 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 105.05 | 195.45 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.35 | 0.37 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 1.49 | 1.95 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 2.85 | 3.67 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 303.88 | 306.58 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.18 | 0.19 | 100% | 2.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.44 | 0.46 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 1.04 | 1.08 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 1.73 | 3.05 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 4.91 | 6.41 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 5.05 | 5.79 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 36.64 | 36.94 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 140.61 | 170.24 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 1.15 | 2.55 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 4.21 | 4.25 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 35.70 | 35.92 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 99.78 | 112.45 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 1207.76 | 4.06 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 1540.91 | 4.19 | 5 | 25 | 80% | 0 |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 16125.57 | 111.51 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 225696.93 | 1539.48 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 7.08 | 27.55 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 11.50 | 13.53 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 47.67 | 78.69 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 139.25 | 150.73 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.28 | 0.53 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.46 | 0.53 | 100% | 34.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.65 | 1.93 | 100% | 7.00 | -27.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 2941.45 | 2976.98 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.21 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.25 | 0.27 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.44 | 0.49 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 2086.58 | 2109.04 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 2.55 | 2.77 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 4.13 | 4.41 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 6.19 | 6.74 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 11.00 | 28.66 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 2.33 | 7.86 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 3.82 | 3.83 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 502.80 | 555.24 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | no | 2527.56 | 2601.12 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 304.61 | 3.05 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 414.73 | 4.58 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 1550.06 | 9.79 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 4761.08 | 102.36 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 5.35 | 9.75 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 6.27 | 9.74 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 12.52 | 17.79 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 75.27 | 133.60 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 0.18 | 0.21 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.28 | 0.29 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.52 | 0.60 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 59.78 | 96.12 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 0.92 | 1.45 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 1.29 | 1.36 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 2.11 | 4.39 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 48.24 | 121.15 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 1.90 | 3.31 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 4.49 | 4.66 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 5.87 | 8.86 | 100% | 205.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 88.64 | 90.22 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261202T060425Z.json) | yes | 3.02 | 3.07 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 6.09 | 14.82 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261202T060425Z.json) | yes | 36.29 | 42.50 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261202T060425Z.json) | yes | 239.89 | 254.13 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | no | 165.17 | 0.32 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 1.05 | 1.17 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.21 | 0.24 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.22 | 0.23 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.22 | 0.23 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.24 | 0.30 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 0.23 | 0.25 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 2276.03 | 44.66 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 17.44 | 32.27 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 97.58 | 144.54 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261202T060425Z.json) | yes | 18.95 | 29.47 | 100% | 75.00 | 0.00 | pass |
