# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261224T060309Z.json`

- Generated at: 20261224T060309Z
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
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 6 | 2641.71 | 3.44 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | no | 8 | 5379.34 | 5.55 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 6 | 33361.81 | 63.67 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 6 | 206232.88 | 258.90 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 326.31 | 3.09 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 516.42 | 4.91 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 3906.47 | 62.82 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 6368.31 | 83.76 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 1.81 | 2.03 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 2.06 | 4.01 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 5.96 | 10.54 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 116.77 | 232.30 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.22 | 0.27 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 1.13 | 1.35 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 2.08 | 2.35 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 154.66 | 156.87 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.12 | 0.14 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.14 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.31 | 0.42 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 0.81 | 0.85 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 3.70 | 4.29 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 9.63 | 10.37 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 10.19 | 11.96 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 280.32 | 420.24 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 3.68 | 3.79 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 10.10 | 30.82 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 26.38 | 29.60 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 142.87 | 144.93 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 200.97 | 1.81 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 173.14 | 1.99 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 1310.09 | 13.34 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 6124.38 | 134.71 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 4.11 | 6.91 | 100% | 262.00 | +252.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 4.26 | 6.38 | 100% | 15.00 | +5.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 5.13 | 7.96 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 131.88 | 355.17 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.16 | 0.19 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.50 | 0.53 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.74 | 2.35 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 135.17 | 136.11 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.13 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.14 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.37 | 0.43 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 0.85 | 0.89 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 1.37 | 1.54 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 3.13 | 3.25 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 23.96 | 26.95 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 201.34 | 231.15 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 1.54 | 1.57 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 3.41 | 3.59 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 36.72 | 43.10 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 204.31 | 206.43 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 447.92 | 4.54 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 651.71 | 6.63 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 6199.57 | 110.92 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 9907.33 | 159.59 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 3.58 | 6.10 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 15.74 | 19.40 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 49.91 | 64.05 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 68.27 | 229.01 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.20 | 0.24 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.74 | 0.84 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 1.95 | 2.14 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 164.48 | 167.09 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.14 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.15 | 0.16 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.38 | 0.49 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 0.87 | 0.94 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 13.61 | 21.42 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 13.88 | 15.18 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 182.54 | 190.25 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 719.54 | 1129.91 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 3.19 | 3.22 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 3.41 | 7.97 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 9.04 | 12.07 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 156.82 | 158.56 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 437.07 | 2.01 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 322.61 | 2.33 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 3371.56 | 46.64 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 5941.80 | 80.56 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 3.12 | 8.13 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 3.24 | 7.26 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 17.04 | 21.59 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 69.41 | 140.73 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.25 | 0.28 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 1.19 | 1.77 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 2.08 | 2.72 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 271.11 | 273.36 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.15 | 0.17 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.19 | 0.23 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.58 | 0.64 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 0.97 | 1.24 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 3.79 | 5.34 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 4.38 | 4.99 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 30.35 | 31.29 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 124.00 | 158.54 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 1.65 | 3.46 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 3.76 | 3.80 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 30.98 | 31.26 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 89.52 | 105.88 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 1293.79 | 2.34 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 862.45 | 3.91 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 13493.49 | 91.12 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 177721.59 | 1064.68 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 5.92 | 22.91 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 9.04 | 11.50 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 43.19 | 67.86 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 126.96 | 133.42 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.19 | 0.21 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.24 | 0.53 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.50 | 0.57 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 1991.75 | 2101.52 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.17 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.18 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.46 | 0.51 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 1455.76 | 1500.15 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 2.24 | 3.44 | 0% | 0.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 2.43 | 2.58 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 5.17 | 5.81 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 6.54 | 8.81 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 3.11 | 8.63 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 4.97 | 4.99 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 404.90 | 432.34 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | no | 1746.52 | 1773.70 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 277.67 | 2.85 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 376.96 | 4.85 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 1372.87 | 8.51 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 3877.23 | 78.78 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 4.48 | 7.61 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 5.57 | 8.84 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 12.97 | 16.05 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 54.14 | 80.86 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.15 | 0.18 | 100% | 217.00 | +191.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 0.16 | 0.18 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.56 | 0.63 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 42.89 | 53.03 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 0.82 | 0.97 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 1.19 | 1.27 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 3.28 | 5.92 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 29.17 | 73.62 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 2.63 | 5.81 | 100% | 57.00 | -148.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 4.45 | 5.46 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 4.57 | 4.90 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 72.22 | 75.14 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261224T060309Z.json) | yes | 2.75 | 2.79 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 5.22 | 12.54 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261224T060309Z.json) | yes | 32.25 | 36.22 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261224T060309Z.json) | yes | 195.50 | 198.45 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | no | 131.66 | 0.28 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.88 | 0.99 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.16 | 0.18 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.19 | 0.20 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.19 | 0.21 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.21 | 0.27 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 0.22 | 0.30 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 2002.38 | 40.68 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 13.93 | 25.74 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 54.63 | 73.78 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261224T060309Z.json) | yes | 53.47 | 59.07 | 100% | 75.00 | 0.00 | pass |
