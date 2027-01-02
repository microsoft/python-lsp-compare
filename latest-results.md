# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20270102T060249Z.json`

- Generated at: 20270102T060249Z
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
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 6 | 2003.18 | 2.61 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | no | 8 | 4396.00 | 4.97 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 6 | 33264.78 | 58.12 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 6 | 152399.41 | 214.82 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 340.52 | 3.33 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 652.00 | 7.24 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 5232.14 | 63.91 | 5 | 25 | 80% | 1 |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 4327.85 | 81.79 | 5 | 25 | 100% | 0 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 1.11 | 1.39 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 2.83 | 6.11 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 9.87 | 11.64 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 97.75 | 241.60 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.11 | 0.12 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.74 | 1.02 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 1.12 | 1.31 | 100% | 7911.00 | +3892.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 116.53 | 133.60 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.08 | 0.08 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.26 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 0.56 | 0.62 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 2.42 | 2.56 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 12.46 | 14.81 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 28.10 | 59.52 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 361.75 | 429.29 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 2.91 | 3.08 | 100% | 273.00 | -10.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 4.04 | 4.93 | 100% | 1500.00 | +1217.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 36.35 | 39.73 | 100% | 283.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 102.28 | 104.26 | 100% | 5639.00 | +5356.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7911.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (1500.00, 273.00, 283.00, 5639.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 122.17 | 0.97 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 142.65 | 1.13 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 980.90 | 9.93 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 4477.70 | 100.24 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 2.70 | 4.93 | 100% | 262.00 | +252.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 2.72 | 5.18 | 100% | 15.00 | +5.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 3.34 | 5.26 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 103.85 | 210.52 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.09 | 0.10 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.12 | 0.16 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.38 | 0.43 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 98.70 | 102.49 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.26 | 0.30 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 0.61 | 0.65 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 1.20 | 2.47 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 1.84 | 2.10 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 19.14 | 22.06 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 148.48 | 191.53 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.76 | 1.90 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.93 | 0.97 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 26.56 | 31.35 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 149.54 | 151.07 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 432.44 | 4.10 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 505.80 | 5.01 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 4734.42 | 81.70 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 14047.59 | 164.72 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 2.34 | 5.47 | 100% | 16.00 | -258.20 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 10.63 | 13.34 | 100% | 1000.00 | +725.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 35.06 | 50.81 | 100% | 6.00 | -268.20 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 56.14 | 188.59 | 100% | 274.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.12 | 0.17 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.55 | 0.66 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 1.21 | 1.45 | 100% | 2764.00 | +2414.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 122.11 | 123.25 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.29 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 0.58 | 0.68 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 11.83 | 12.38 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 11.91 | 16.43 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 135.25 | 142.64 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 758.57 | 2521.98 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 2.40 | 2.89 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 4.95 | 5.52 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 8.06 | 10.58 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 115.49 | 119.39 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 274.20, 6.00).
- dataframe groupby hover: result differences detected (2764.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 301.02 | 1.33 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 220.90 | 1.51 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 2516.62 | 33.28 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 4287.08 | 57.04 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 1.42 | 5.14 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 2.12 | 5.67 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 4.77 | 7.53 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 48.66 | 107.66 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.15 | 0.17 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.66 | 0.70 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.78 | 0.85 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 189.39 | 191.67 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.09 | 0.10 | 100% | 2.00 | +1.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 0.63 | 0.68 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.69 | 1.92 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 1.11 | 2.89 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.84 | 0.89 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 3.12 | 4.27 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 25.63 | 31.89 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 98.34 | 147.57 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 2.06 | 2.06 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 2.60 | 4.46 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 20.88 | 21.01 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 61.84 | 67.35 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 600.26 | 2.72 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 968.06 | 2.87 | 5 | 25 | 80% | 0 |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 10399.55 | 52.76 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 131303.02 | 942.11 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 6.73 | 8.50 | 100% | 788.00 | +665.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 7.14 | 15.80 | 100% | 15.00 | -108.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 42.95 | 60.48 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 80.16 | 83.30 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.26 | 0.71 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.30 | 0.66 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.30 | 0.41 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 1780.64 | 1821.12 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.10 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.20 | 0.25 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.25 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 1310.07 | 1371.16 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 1.43 | 1.55 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 3.56 | 6.35 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 3.63 | 4.71 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 4.72 | 5.52 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 2.89 | 2.99 | 100% | 7.00 | -23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 3.12 | 5.85 | 100% | 33.00 | +3.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 215.56 | 223.17 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | no | 1538.22 | 1563.59 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 193.05 | 1.95 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 265.59 | 2.98 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 992.28 | 6.22 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 2365.05 | 43.91 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 3.66 | 7.65 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 4.10 | 6.69 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 7.15 | 11.77 | 100% | 276.20 | +262.20 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 32.62 | 66.64 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.09 | 0.11 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.15 | 0.23 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.37 | 0.45 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 4.01 | 4.47 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 0.58 | 0.63 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 0.83 | 0.94 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 1.00 | 1.04 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 1.76 | 2.77 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 2.33 | 3.60 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 3.14 | 3.62 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 3.18 | 3.71 | 100% | 205.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 47.80 | 50.44 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270102T060249Z.json) | yes | 1.60 | 1.64 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 3.50 | 11.08 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20270102T060249Z.json) | yes | 23.28 | 24.79 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270102T060249Z.json) | yes | 134.15 | 139.13 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.20, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | no | 90.48 | 0.15 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.52 | 0.63 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.09 | 0.10 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.11 | 0.12 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.10 | 0.11 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.12 | 0.18 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 0.10 | 0.11 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 1564.24 | 35.03 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 14.07 | 23.18 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 71.86 | 102.77 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270102T060249Z.json) | yes | 19.16 | 38.30 | 100% | 75.00 | 0.00 | pass |
