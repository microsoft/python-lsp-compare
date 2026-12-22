# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261222T060313Z.json`

- Generated at: 20261222T060313Z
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
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 6 | 2919.64 | 3.86 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | no | 8 | 6060.22 | 6.72 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 6 | 40555.54 | 82.09 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 6 | 257216.15 | 356.39 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 354.16 | 3.27 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 676.37 | 5.96 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 4710.52 | 81.04 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 7508.10 | 100.39 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 1.75 | 2.03 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.60 | 6.94 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 5.57 | 9.97 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 162.08 | 322.75 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.23 | 0.24 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 1.09 | 1.33 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 1.84 | 2.01 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 174.21 | 175.83 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.16 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.22 | 0.24 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.39 | 0.46 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 1.05 | 1.10 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 4.57 | 4.83 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 10.63 | 11.90 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 18.71 | 41.26 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 360.24 | 465.44 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 3.58 | 3.61 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.43 | 4.57 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 37.90 | 41.07 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 160.06 | 161.74 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 213.31 | 1.83 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 201.22 | 2.43 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 1462.91 | 14.00 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 7329.90 | 152.63 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 4.08 | 7.03 | 100% | 262.00 | +252.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.20 | 6.11 | 100% | 15.00 | +5.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 4.72 | 7.94 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 138.85 | 359.43 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.18 | 0.19 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.34 | 0.64 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.54 | 0.61 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 150.23 | 151.94 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.17 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.18 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.38 | 0.44 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 1.06 | 1.08 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 3.10 | 3.26 | 100% | 104.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.42 | 4.62 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 26.01 | 28.44 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 235.92 | 238.27 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 1.64 | 1.67 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 2.99 | 3.70 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 38.35 | 45.22 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 237.10 | 239.22 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 565.53 | 6.38 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 680.21 | 7.09 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 7512.90 | 128.24 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 12552.83 | 220.53 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.34 | 6.59 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 15.99 | 20.22 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 56.93 | 73.15 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 81.01 | 274.59 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.21 | 0.23 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.67 | 0.71 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.46 | 8.17 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 186.12 | 188.59 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.17 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.38 | 0.43 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 1.07 | 1.08 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 1.99 | 2.94 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 13.36 | 18.25 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 15.88 | 16.85 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 224.84 | 228.20 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 1009.75 | 1320.93 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 3.21 | 3.25 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 7.75 | 7.97 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 10.82 | 12.53 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 172.26 | 173.39 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 460.86 | 2.59 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 377.09 | 3.11 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 3923.85 | 54.45 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 6858.04 | 106.18 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 3.20 | 8.43 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 3.56 | 7.71 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 19.25 | 25.90 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 153.50 | 325.64 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.33 | 0.36 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 1.19 | 1.22 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 1.46 | 2.04 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 299.97 | 305.42 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.21 | 0.21 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.28 | 0.30 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.45 | 0.52 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 1.19 | 1.29 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 3.17 | 8.16 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 6.89 | 7.26 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 38.97 | 40.63 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 146.80 | 183.77 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.77 | 17.19 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 4.92 | 5.48 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 37.27 | 38.54 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 104.32 | 115.73 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 1388.73 | 3.65 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 1012.15 | 4.94 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 16364.49 | 113.45 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 223355.79 | 1551.05 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 6.75 | 26.32 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 12.35 | 16.63 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 51.15 | 83.24 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 157.76 | 164.91 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.21 | 0.22 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.25 | 0.48 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.48 | 0.56 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 2923.24 | 2956.02 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.21 | 0.24 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.21 | 0.23 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.45 | 0.50 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 2104.23 | 2156.51 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 2.48 | 2.55 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 6.56 | 14.24 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 6.94 | 10.08 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 7.13 | 10.12 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.48 | 10.37 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 4.98 | 5.17 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 508.03 | 542.73 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | no | 2567.56 | 2599.06 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 282.71 | 2.92 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 418.88 | 5.66 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 1540.94 | 9.05 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 4651.42 | 99.83 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 5.00 | 8.19 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 5.71 | 9.27 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 16.83 | 23.91 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 70.76 | 124.69 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 0.19 | 0.20 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.26 | 0.27 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.52 | 0.61 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 111.98 | 256.33 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 0.80 | 0.92 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 1.22 | 1.31 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 3.53 | 5.86 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 4.06 | 5.06 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 4.42 | 15.37 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 4.80 | 5.91 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 4.81 | 5.63 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 89.25 | 93.25 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261222T060313Z.json) | yes | 2.65 | 2.67 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 3.25 | 3.46 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261222T060313Z.json) | yes | 34.17 | 38.87 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261222T060313Z.json) | yes | 223.09 | 228.46 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | no | 142.48 | 0.30 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.96 | 1.00 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.18 | 0.20 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.22 | 0.23 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.21 | 0.22 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.24 | 0.31 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 0.22 | 0.24 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 2206.15 | 46.62 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 10.92 | 11.80 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 75.01 | 114.29 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261222T060313Z.json) | yes | 53.93 | 61.77 | 100% | 75.00 | 0.00 | pass |
