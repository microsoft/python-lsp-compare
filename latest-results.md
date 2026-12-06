# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261206T060307Z.json`

- Generated at: 20261206T060307Z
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
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 6 | 2103.29 | 2.56 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | no | 8 | 4469.01 | 6.10 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 6 | 23347.09 | 33.21 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 6 | 164084.70 | 224.61 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 255.41 | 2.49 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 439.46 | 4.06 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 3068.60 | 47.90 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 4447.55 | 63.16 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 1.16 | 1.45 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.75 | 3.79 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 5.07 | 9.94 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 98.15 | 177.05 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.13 | 0.16 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.99 | 1.44 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.07 | 1.59 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 112.63 | 118.52 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.29 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 0.59 | 0.64 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 2.32 | 2.63 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 8.70 | 9.93 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 15.73 | 42.34 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 209.93 | 335.24 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.67 | 2.63 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 2.35 | 2.39 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 23.23 | 25.95 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 102.14 | 104.60 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 126.64 | 1.18 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 150.85 | 1.26 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 1019.29 | 10.72 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 4518.13 | 101.59 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.86 | 2.07 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 3.04 | 5.27 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 3.67 | 5.99 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 101.68 | 210.78 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.09 | 0.11 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.13 | 0.17 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.33 | 0.40 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 102.31 | 105.57 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.08 | 0.08 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.25 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 0.60 | 0.67 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.83 | 4.57 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.50 | 2.79 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 2.14 | 2.44 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 19.65 | 23.71 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 150.82 | 208.12 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.96 | 0.99 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.55 | 2.36 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 29.70 | 34.35 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 152.55 | 155.93 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 401.26 | 4.23 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 487.37 | 5.34 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 5308.11 | 44.64 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 4680.85 | 79.45 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 4.43 | 5.88 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 11.93 | 14.41 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 35.65 | 47.78 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 53.42 | 179.67 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.13 | 0.17 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.51 | 0.59 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 3.48 | 4.71 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 118.09 | 123.49 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.23 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 0.61 | 0.64 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 3.22 | 5.74 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 8.56 | 9.30 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 12.47 | 13.15 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 130.38 | 136.65 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 162.73 | 190.84 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.44 | 4.69 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 2.12 | 2.24 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 6.32 | 9.47 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 112.50 | 115.69 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 234.71 | 1.70 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 327.66 | 2.10 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 2514.71 | 34.70 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 4083.94 | 55.71 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.67 | 4.90 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 2.29 | 5.83 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 13.09 | 17.12 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 47.48 | 103.29 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.20 | 0.24 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 2.17 | 4.99 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 2.63 | 3.26 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 187.11 | 194.09 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.09 | 0.10 | 100% | 2.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.26 | 0.34 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 0.69 | 0.80 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.71 | 2.36 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 3.41 | 6.60 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 3.53 | 4.89 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 21.45 | 21.72 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 90.52 | 115.69 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 2.08 | 7.35 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 2.40 | 2.49 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 21.82 | 22.25 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 67.49 | 74.21 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 917.27 | 2.09 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 777.02 | 2.50 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 10414.14 | 54.33 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 143560.08 | 998.08 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 7.06 | 8.85 | 100% | 788.00 | +665.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 8.60 | 18.23 | 100% | 15.00 | -108.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 44.09 | 59.72 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 85.69 | 91.83 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.12 | 0.14 | 100% | 7.00 | -27.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.27 | 0.33 | 100% | 34.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.63 | 1.72 | 100% | 48.00 | +14.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 1906.64 | 2015.30 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.10 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.15 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.25 | 0.28 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 1372.12 | 1396.16 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.71 | 1.71 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 1.60 | 1.81 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 2.95 | 3.75 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 4.32 | 5.46 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.38 | 0.40 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 2.28 | 2.41 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 222.70 | 240.83 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | no | 1624.35 | 1678.07 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 197.93 | 2.07 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 283.18 | 3.47 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 1022.25 | 6.96 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 2794.16 | 49.66 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 3.21 | 6.19 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 4.24 | 6.78 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 6.67 | 12.11 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 38.64 | 83.61 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.09 | 0.11 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.13 | 0.14 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.33 | 0.37 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 7.13 | 10.42 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 0.78 | 0.85 | 100% | 2.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 0.79 | 1.03 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1.59 | 2.91 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 1.86 | 2.82 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 3.47 | 3.86 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 3.85 | 4.93 | 100% | 205.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 4.17 | 8.16 | 100% | 57.00 | -148.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 55.25 | 61.09 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261206T060307Z.json) | yes | 1.79 | 1.82 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 4.81 | 14.87 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261206T060307Z.json) | yes | 26.65 | 35.73 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261206T060307Z.json) | yes | 145.42 | 181.69 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | no | 92.37 | 0.15 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.51 | 0.61 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.09 | 0.09 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.10 | 0.11 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.09 | 0.09 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.11 | 0.16 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 0.10 | 0.11 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 1881.17 | 54.45 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 11.00 | 19.86 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 102.75 | 121.21 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261206T060307Z.json) | yes | 49.61 | 55.75 | 100% | 75.00 | 0.00 | pass |
