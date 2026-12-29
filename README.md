# Learn PHP

A short introduction to PHP: features, syntax, benefits, examples and a contact page.

Live: https://learnphp.shadw.app

## Why it is static

PHP only runs on a PHP server. On a static host a `.php` file is sent as it is, so the browser downloads it.
This site is therefore plain HTML, CSS and a little JavaScript, already built in `site/`. No build step runs on the host.

## Edit

Change `_src/build.py` (all page text) or `site/styles.css`, then:

```
python _src/build.py
```

The code samples are in `_src/examples/`; each `.out` file is what `php <file>` printed.

## Contact form

There is no backend. The form opens a prefilled public issue on this repository.

## Older versions

The Laravel version is on the `legacy-2026-12-28` branch.

See `CONTRIBUTING.md` and `LICENSE`.
