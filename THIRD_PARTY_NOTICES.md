# Third-party notices

This inventory describes the Windows Python 3.12 candidate and the runtime dependency set exported from `uv.lock` with `uv export --locked --offline --no-dev --no-hashes --no-emit-project`. It covers packages installed separately from their distributions. This repository does not include a Python environment, third-party wheels, or vendored dependency source.

## Scientific and UI dependencies

| Package | Locked version | Installed metadata or wheel notice | Upstream reference |
| --- | --- | --- | --- |
| Streamlit | 1.68.0 | Apache-2.0 | [License](https://github.com/streamlit/streamlit/blob/develop/LICENSE) |
| Plotly | 6.9.0 | MIT | [License](https://github.com/plotly/plotly.py/blob/main/LICENSE.txt) |
| NumPy | 2.5.5 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 in metadata. The installed Windows wheel also documents bundled components | [License](https://github.com/numpy/numpy/blob/main/LICENSE.txt) |
| SciPy | 1.18.1 | BSD-3-Clause source license. The installed Windows wheel also documents bundled components | [License](https://github.com/scipy/scipy/blob/main/LICENSE.txt) |
| scikit-learn | 1.10.0 | BSD-3-Clause | [License](https://github.com/scikit-learn/scikit-learn/blob/main/COPYING) |
| pandas | 3.1.2 | BSD-3-Clause with additional installed notices for bundled code | [License](https://github.com/pandas-dev/pandas/blob/main/LICENSE) |
| PyArrow | 26.0.1 | Apache-2.0 with installed LICENSE and NOTICE details for bundled software | [Upstream package](https://github.com/apache/arrow/tree/main/python) |
| Pillow | 13.0.0 | MIT-CMU with additional installed notices for bundled components | [License](https://github.com/python-pillow/Pillow/blob/main/LICENSE) |

NumPy and SciPy Windows wheel notices name OpenBLAS, LAPACK, and GCC runtime code. The GCC runtime notice identifies GPL-3.0-or-later with the GCC Runtime Library Exception 3.1 for the specified bundled code. That notice is separate from the primary NumPy and SciPy licenses. pandas, PyArrow, and Pillow also carry additional bundled notices. Platform-specific wheels may carry different components and notices.

## Remaining runtime dependencies

| License recorded | Packages and locked versions |
| --- | --- |
| Apache-2.0 | pydeck 0.9.4, python-multipart 0.0.34, requests 2.34.2, tzdata 2026.6, watchdog 7.1.1 |
| Apache-2.0 OR BSD-2-Clause | packaging 26.4 |
| BSD-3-Clause | altair 6.4.0, click 8.5.1, cloudpickle 3.1.3, idna 3.22, itsdangerous 2.2.0, Jinja2 3.1.6, joblib 1.6.0, MarkupSafe 3.0.4, protobuf 7.37.0, python-dateutil 4.0.0, starlette 1.10.0, threadpoolctl 3.8.0, uvicorn 0.56.0, websockets 17.4 |
| MIT | anyio 4.16.0, attrs 26.1.0, charset-normalizer 3.5.3, h11 0.16.0, jsonschema 4.26.0, jsonschema-specifications 2025.9.1, narwhals 2.31.0, referencing 0.37.0, rpds-py 2026.9.1, urllib3 2.8.0 |
| MPL-2.0 | certifi 2026.11.20 |
| PSF-2.0 | typing-extensions 4.16.0 |

Watchdog is conditional in the lockfile and is excluded on Darwin. For packages without a machine-readable license expression, the review used the installed license field, classifiers, or included license text as available. The distributions' own LICENSE, NOTICE, and related files are the authoritative notices for the installed artifacts.

## Development tools in the lockfile

| License recorded | Packages and locked versions |
| --- | --- |
| MIT | iniconfig 2.3.1, pluggy 1.7.0, pytest 9.2.0, Ruff 0.17.7 |
| BSD-2-Clause | Pygments 2.21.0 |
| BSD-3-Clause | colorama 0.4.6 (Windows) |

The notice inventory does not grant a project license. The release plan covers a source checkout with independent installation through uv. Any later distribution that bundles platform wheels or a container image needs a fresh review of those exact artifacts and preservation of their notices.
