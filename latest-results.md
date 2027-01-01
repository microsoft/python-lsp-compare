# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20270101T060310Z.json`

- Generated at: 20270101T060310Z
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
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 6 | 2396.69 | 3.48 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | no | 8 | 4585.64 | 4.30 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 6 | 39495.98 | 72.05 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 6 | 175622.35 | 241.23 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 434.95 | 5.38 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 725.80 | 8.73 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 5846.86 | 69.54 | 5 | 25 | 80% | 1 |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 4764.75 | 91.78 | 5 | 25 | 100% | 0 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 1.34 | 1.65 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 3.99 | 6.60 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 14.88 | 23.02 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 97.19 | 236.61 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.12 | 0.13 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 1.26 | 1.85 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 3.73 | 4.80 | 100% | 7911.00 | +3892.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 126.76 | 129.25 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.23 | 0.34 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 0.74 | 0.87 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 1.19 | 2.49 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 2.74 | 3.03 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 20.85 | 21.09 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 31.10 | 68.70 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 405.29 | 478.19 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 3.61 | 6.43 | 100% | 1500.00 | +1217.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 4.50 | 5.27 | 100% | 273.00 | -10.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 37.26 | 39.82 | 100% | 283.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 120.25 | 121.70 | 100% | 5639.00 | +5356.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7911.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (1500.00, 273.00, 283.00, 5639.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 134.09 | 1.21 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 161.05 | 1.50 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 1135.09 | 11.42 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 5091.00 | 111.46 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 3.39 | 5.79 | 100% | 262.00 | +252.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 3.62 | 5.82 | 100% | 15.00 | +5.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 4.02 | 5.87 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 113.31 | 304.14 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.10 | 0.13 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.12 | 0.18 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.50 | 0.57 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 113.18 | 115.61 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.09 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.24 | 0.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 0.66 | 0.71 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.94 | 1.07 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 2.83 | 3.81 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 21.61 | 23.00 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 167.05 | 223.11 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 1.06 | 1.14 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 1.26 | 2.57 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 30.73 | 35.42 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 163.12 | 168.55 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 483.22 | 3.55 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 605.46 | 6.56 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 5148.80 | 91.56 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 16430.74 | 196.01 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 3.15 | 5.94 | 100% | 16.00 | -258.20 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 12.66 | 15.74 | 100% | 1000.00 | +725.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 39.49 | 50.98 | 100% | 6.00 | -268.20 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 64.88 | 212.11 | 100% | 274.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.13 | 0.16 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.70 | 0.89 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 1.36 | 1.68 | 100% | 2764.00 | +2414.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 128.59 | 130.85 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.12 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.23 | 0.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 0.67 | 0.72 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 10.60 | 21.38 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 16.51 | 17.05 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 167.33 | 182.40 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 903.52 | 3048.68 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 2.54 | 5.97 | 100% | 943.00 | -3349.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 3.41 | 4.42 | 100% | 4441.00 | +149.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 10.71 | 14.84 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 121.71 | 127.94 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 274.20, 6.00).
- dataframe groupby hover: result differences detected (2764.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 267.90 | 2.06 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 374.09 | 2.19 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 2809.63 | 38.04 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 4444.17 | 59.96 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 2.63 | 6.65 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 3.87 | 6.13 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 15.50 | 18.96 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 39.42 | 71.59 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.17 | 0.21 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 1.83 | 3.44 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 2.08 | 2.75 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 208.01 | 213.54 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.09 | 0.10 | 100% | 2.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.33 | 0.38 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 0.74 | 0.92 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.88 | 2.53 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.97 | 1.03 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 4.79 | 6.51 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 25.69 | 26.29 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 100.29 | 127.49 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 2.60 | 2.79 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 3.14 | 7.39 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 25.96 | 26.07 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 72.26 | 79.42 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 1063.89 | 2.95 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 714.28 | 3.27 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 13229.70 | 88.12 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 152280.55 | 1063.08 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 6.77 | 26.66 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 8.61 | 10.41 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 52.15 | 77.16 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 83.45 | 86.86 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.21 | 0.55 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.29 | 0.38 | 100% | 34.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.31 | 0.90 | 100% | 7.00 | -27.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 1955.80 | 2043.98 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.11 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.30 | 0.39 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 1508.71 | 1681.99 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 4.05 | 5.34 | 100% | 23.00 | +23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 5.20 | 11.12 | 0% | 0.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 5.34 | 8.53 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 6.32 | 19.71 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 2.45 | 6.48 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 3.25 | 3.37 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 382.53 | 403.48 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | no | 1761.11 | 1816.08 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 213.05 | 2.14 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 318.47 | 4.21 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 1126.05 | 6.94 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 2810.97 | 51.81 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 4.28 | 6.36 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 4.37 | 7.17 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 12.52 | 17.44 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 36.85 | 73.86 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.10 | 0.12 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.39 | 0.48 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 1.28 | 2.97 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 7.54 | 10.61 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 0.64 | 0.78 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 0.88 | 0.99 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 1.81 | 2.93 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 1.94 | 2.24 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 3.48 | 4.73 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 3.61 | 4.05 | 100% | 225.00 | +20.00 | pass |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 4.17 | 13.71 | 100% | 57.00 | -148.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 57.56 | 68.22 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 1.27 | 2.52 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20270101T060310Z.json) | yes | 1.73 | 1.76 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20270101T060310Z.json) | yes | 25.91 | 28.49 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20270101T060310Z.json) | yes | 155.15 | 194.09 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | no | 109.29 | 0.17 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.59 | 0.70 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.10 | 0.12 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.13 | 0.14 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.12 | 0.12 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.12 | 0.19 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 0.12 | 0.13 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 1376.80 | 20.21 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 7.24 | 8.85 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 49.43 | 50.16 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20270101T060310Z.json) | yes | 3.97 | 4.24 | 100% | 75.00 | 0.00 | pass |
