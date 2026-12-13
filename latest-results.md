# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261213T060336Z.json`

- Generated at: 20261213T060336Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.4.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.4.0/ty-x86_64-unknown-linux-gnu/ty |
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
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 6 | 1907.51 | 2.08 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | no | 8 | 3978.21 | 5.28 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 6 | 20092.17 | 27.49 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 6 | 148274.12 | 207.71 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 237.23 | 1.91 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 404.75 | 3.32 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 2382.73 | 34.84 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 4167.51 | 52.31 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 1.06 | 1.25 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 1.33 | 2.60 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 3.64 | 6.64 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 68.29 | 167.97 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.13 | 0.16 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.79 | 1.13 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 1.03 | 1.14 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 98.18 | 98.85 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.23 | 0.29 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 0.56 | 0.61 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 2.26 | 2.48 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 6.09 | 7.37 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 12.01 | 30.88 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 154.03 | 216.41 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 2.16 | 2.19 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 2.16 | 2.81 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 15.52 | 17.52 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 92.25 | 93.13 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 110.61 | 0.69 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 130.14 | 1.10 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 861.48 | 8.55 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 3931.67 | 87.98 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 1.13 | 3.35 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 2.52 | 4.61 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 2.86 | 4.66 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 86.68 | 170.39 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.08 | 0.10 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.13 | 0.17 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.33 | 0.36 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 90.06 | 93.88 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.07 | 0.08 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.24 | 0.29 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 0.55 | 0.59 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 1.79 | 3.61 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 1.83 | 2.04 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 15.44 | 16.11 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 129.84 | 161.66 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.32 | 0.35 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.98 | 0.99 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 23.87 | 28.21 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 132.77 | 134.91 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 295.96 | 3.17 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 429.52 | 4.19 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 4885.38 | 42.96 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 3978.04 | 73.93 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 1.07 | 3.48 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 9.99 | 12.80 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 48.98 | 161.80 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 58.75 | 149.48 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.11 | 0.13 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.50 | 0.52 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 3.08 | 3.79 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 102.88 | 104.11 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.20 | 0.28 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 0.52 | 0.56 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 2.35 | 2.96 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 7.18 | 9.94 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 8.68 | 10.07 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 108.32 | 111.76 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 159.99 | 195.89 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 2.09 | 2.47 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 2.17 | 5.15 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 5.13 | 6.32 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 99.19 | 99.85 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 275.81 | 1.08 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 207.23 | 1.43 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 2199.20 | 29.67 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 3546.49 | 47.70 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 1.97 | 5.48 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 3.52 | 7.28 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 11.24 | 13.18 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 37.58 | 76.21 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.16 | 0.18 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.64 | 0.67 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 1.02 | 1.11 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 162.08 | 164.02 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.08 | 0.08 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.14 | 0.15 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.32 | 0.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 0.69 | 0.87 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.79 | 0.83 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 2.76 | 3.35 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 18.52 | 18.73 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 80.60 | 101.68 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.30 | 0.34 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 2.19 | 2.21 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 19.63 | 21.94 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 55.17 | 61.68 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 725.21 | 2.11 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 836.97 | 2.13 | 5 | 25 | 80% | 0 |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 8880.38 | 43.52 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 130393.83 | 939.69 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 4.35 | 17.01 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 5.92 | 7.99 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 32.90 | 51.35 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 73.11 | 87.74 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.09 | 0.12 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.15 | 0.37 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.28 | 0.34 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 1795.40 | 1813.18 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.09 | 0.10 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.28 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 1271.53 | 1315.89 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 1.55 | 1.70 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 2.35 | 2.68 | 100% | 23.00 | +23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 4.03 | 14.02 | 0% | 0.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 4.72 | 6.88 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 2.03 | 7.18 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 2.10 | 2.13 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 179.40 | 197.66 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | no | 1556.88 | 1589.03 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 178.18 | 1.73 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 229.68 | 2.38 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 882.99 | 5.43 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 2256.60 | 44.68 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 3.46 | 5.91 | 100% | 497.00 | +483.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 3.64 | 5.65 | 100% | 14.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 6.06 | 10.29 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 26.43 | 46.01 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.08 | 0.10 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.11 | 0.13 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.36 | 0.43 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 3.82 | 4.02 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 0.71 | 1.31 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 0.75 | 0.84 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 1.02 | 1.07 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 2.28 | 2.94 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 2.47 | 3.21 | 100% | 205.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 2.72 | 3.13 | 100% | 225.00 | +20.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 2.88 | 7.64 | 100% | 57.00 | -148.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 66.35 | 138.27 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.59 | 0.61 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261213T060336Z.json) | yes | 1.62 | 1.65 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261213T060336Z.json) | yes | 19.97 | 22.37 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261213T060336Z.json) | yes | 125.76 | 127.17 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | no | 83.41 | 0.15 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.47 | 0.53 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.12 | 0.14 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.12 | 0.13 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.09 | 0.11 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.11 | 0.16 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 0.10 | 0.11 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 1741.02 | 50.41 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 7.84 | 11.64 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 92.01 | 100.38 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261213T060336Z.json) | yes | 51.38 | 63.66 | 100% | 75.00 | 0.00 | pass |
