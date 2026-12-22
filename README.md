# phalanx-pilot-py

A tiny Python package of small text and number helpers. It has no third-party
dependencies and requires Python 3.12 or newer.

This repository is a **Phalanx acceptance target**. It exists so
[Phalanx](https://github.com/caltseng/phalanx) end-to-end musters have a small,
real repository with CI, a protected default branch, and open issues to work on.

`pilot.truncate("hello world", 8)` returns `"hello..."`. Text that fits is
returned unchanged. You can pass a custom `suffix`; `width` must be at least
as long as that suffix, or `truncate` raises `ValueError`.

## Test

```sh
python -m unittest discover -s tests -v
```
