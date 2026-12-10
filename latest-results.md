# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261210T060412Z.json`

- Generated at: 20261210T060412Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.3.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.3.0/ty-x86_64-unknown-linux-gnu/ty |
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
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 6 | 3064.49 | 3.85 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | no | 8 | 6094.23 | 6.78 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 6 | 40007.98 | 76.13 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 6 | 258280.66 | 360.53 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 379.88 | 3.75 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 666.63 | 6.40 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 5184.09 | 84.62 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 7593.34 | 107.88 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 1.78 | 1.98 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 4.26 | 6.37 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 6.45 | 9.19 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 192.66 | 307.16 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.28 | 0.29 | 100% | 4232.00 | +213.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 1.48 | 1.69 | 100% | 7910.00 | +3891.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 1.97 | 3.69 | 100% | 4019.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 178.62 | 187.85 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.19 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.49 | 0.57 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 1.08 | 1.15 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 4.14 | 4.28 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 12.22 | 13.11 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 21.85 | 41.91 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 382.94 | 527.87 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 4.22 | 4.40 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 4.29 | 4.57 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 31.26 | 36.37 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 162.89 | 166.83 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 193.93 | 1.95 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 218.97 | 2.05 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 1502.88 | 14.69 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 7421.79 | 165.31 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 1.88 | 3.37 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 4.70 | 7.89 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 4.83 | 7.94 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 189.60 | 547.81 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.20 | 0.21 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.54 | 0.61 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 1.88 | 2.93 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 151.86 | 153.24 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.23 | 0.25 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.38 | 0.42 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 1.05 | 1.08 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 2.26 | 4.08 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 3.36 | 3.63 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 26.70 | 29.07 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 244.03 | 285.51 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 1.82 | 1.84 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 3.48 | 3.59 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 40.99 | 47.50 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 240.01 | 244.18 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 552.40 | 5.11 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 709.32 | 7.69 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 7694.85 | 138.62 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 11162.26 | 177.91 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 2.44 | 6.14 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 18.10 | 22.05 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 79.10 | 269.38 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 104.59 | 254.76 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.23 | 0.27 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.62 | 0.67 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 2.05 | 2.18 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 183.58 | 187.58 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.16 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.22 | 0.24 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.39 | 0.46 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 1.04 | 1.09 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 16.24 | 17.04 | 100% | 448.00 | +8.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 16.58 | 22.01 | 100% | 274.00 | -166.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 224.51 | 234.53 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 798.15 | 1259.64 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 3.73 | 3.94 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 4.25 | 10.08 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 11.31 | 14.94 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 179.36 | 182.40 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 431.60 | 1.10 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 327.49 | 2.55 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 3900.41 | 52.35 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 6830.54 | 94.94 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 2.10 | 5.79 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 3.20 | 8.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 18.08 | 21.69 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 93.68 | 187.13 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.34 | 0.35 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 1.18 | 1.25 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 1.94 | 3.34 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 300.86 | 303.53 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.18 | 0.19 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.32 | 0.34 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.41 | 0.54 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 1.09 | 1.13 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 1.39 | 1.48 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 4.86 | 5.40 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 40.42 | 43.28 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 140.82 | 173.84 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.52 | 0.53 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 4.18 | 4.21 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 38.64 | 39.02 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 100.46 | 115.19 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 1351.54 | 2.02 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 1135.10 | 3.88 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 16683.93 | 117.94 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 224097.85 | 1560.12 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 8.30 | 20.85 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 10.85 | 13.70 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 48.47 | 74.40 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 146.72 | 155.19 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.20 | 0.23 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.32 | 0.69 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.48 | 0.54 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 2936.55 | 2983.03 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.19 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.27 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.45 | 0.52 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 2136.03 | 2186.40 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.66 | 0.76 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 2.53 | 2.64 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 4.16 | 4.31 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 6.44 | 7.61 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.57 | 0.60 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 4.02 | 4.04 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 533.86 | 572.92 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | no | 2578.74 | 2607.25 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 293.73 | 3.15 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 400.46 | 3.42 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 1574.41 | 9.26 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 4642.30 | 96.34 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 5.96 | 10.55 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 6.29 | 9.90 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 10.11 | 16.15 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 70.27 | 119.98 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 0.18 | 0.21 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.24 | 0.25 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.49 | 0.55 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 93.72 | 168.29 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.70 | 1.10 | 100% | 2.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 0.77 | 1.05 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 1.24 | 1.33 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 4.07 | 4.95 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 3.82 | 4.17 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 4.17 | 5.18 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 5.05 | 6.02 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 89.61 | 91.39 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 2.20 | 3.94 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261210T060412Z.json) | yes | 2.96 | 3.00 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261210T060412Z.json) | yes | 34.91 | 38.60 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261210T060412Z.json) | yes | 224.02 | 227.60 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | no | 141.07 | 0.28 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.93 | 0.97 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.17 | 0.17 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.19 | 0.21 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.18 | 0.19 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.20 | 0.26 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 0.19 | 0.20 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 2356.60 | 58.63 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 12.93 | 19.87 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 115.82 | 150.42 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261210T060412Z.json) | yes | 47.15 | 51.88 | 100% | 75.00 | 0.00 | pass |
