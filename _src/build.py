"""Writes ../site (committed). The host never runs this: python _src/build.py"""
import html
import re
from pathlib import Path

SRC = Path(__file__).resolve().parent
SITE = SRC.parent / "site"
URL = "https://learnphp.shadw.app"
REPO = "https://github.com/SolutionsAsService/LearnPHP"

FEATURES = [
    ("Open source", "PHP is free to use, and its source code is public."),
    ("Cross-platform", "It runs on Linux, macOS, Windows and most other systems."),
    ("Easy to learn and use", "The syntax is forgiving, and you can start with one file and one function."),
    ("Many databases", "MySQL, PostgreSQL, SQLite and others are supported through PDO and extensions."),
    ("Strong community", "Decades of tutorials, packages on Packagist and active forums."),
    ("Extensive function library", "Strings, arrays, dates, files and networking ship in the box."),
    ("Works with the front end", "PHP integrates with HTML, CSS, and JavaScript, and can emit JSON for scripts to read."),
]
BENEFITS = [
    ("Easy to learn", "PHP is straightforward and easy to start with for beginners."),
    ("Flexible", "PHP is highly flexible and can be embedded within HTML."),
    ("Scalable", "PHP can handle large projects and is scalable."),
    ("Compatible", "PHP is compatible with most servers and databases."),
    ("Community support", "PHP has a large community of developers and extensive documentation."),
]
RULES = [
    "Simple statements end with a semicolon; blocks in <code>{ }</code> do not need one.",
    "Variable names start with a dollar sign, such as <code>$name</code>.",
    "Function and keyword names are not case sensitive, but variable names are.",
]
EXAMPLES = [
    ("date", "Dynamic web pages", "The date() function formats a timestamp. Here a fixed timestamp keeps the output the same every run."),
    ("form", "Form handling", "Always escape what a visitor types with htmlspecialchars() before you print it. The script fakes a POST so it can run in a terminal."),
    ("loop", "Loops, arrays and functions", "foreach walks an array, and a typed function returns a value."),
]
PAGES = [("features", "Features"), ("syntax", "Syntax"), ("benefits", "Benefits"), ("examples", "Examples"), ("contact", "Contact")]

# The colours are php.ini's highlight.* roles, so code here reads the way highlight_file() prints it.
TOKEN = re.compile(
    r"(?P<tag><\?php|\?>)|(?P<com>//[^\n]*|#[^\n]*)|(?P<str>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(?P<var>\$\w+)|(?P<kw>\b(?:echo|foreach|if|else|as|function|return)\b)|(?P<pun>=>|==|[=;:(){}\[\].+*,<>-])")


def highlight(code):
    out, last = [], 0
    for m in TOKEN.finditer(code):
        out.append(html.escape(code[last:m.start()]))
        kind = {"tag": "d", "var": "d", "com": "c", "str": "s", "kw": "k", "pun": "k"}[m.lastgroup]
        out.append(f'<span class="{kind}">{html.escape(m.group())}</span>')
        last = m.end()
    out.append(html.escape(code[last:]))
    return '<span class="d">' + "".join(out) + "</span>"


def read(name):
    d = SRC / "examples"
    return (d / f"{name}.php").read_text("utf-8").rstrip(), (d / f"{name}.out").read_text("utf-8").rstrip()


def code(name):
    src, out = read(name)
    return (f'<figure class="code"><figcaption>{name}.php</figcaption><pre tabindex="0" role="region" aria-label="{name}.php source"><code>{highlight(src)}</code></pre>'
            f'<div class="out"><p>Output of <code>php {name}.php</code></p><pre tabindex="0" role="region" aria-label="Output of {name}.php"><code>{html.escape(out)}</code></pre></div></figure>')


def page(slug, title, desc, body, head_extra="", base=""):
    nav = "".join(
        f'<li><a class="t-{s}" href="{base}{s}.html"' + (' aria-current="page"' if s == slug else "") + f">{label}</a></li>"
        for s, label in PAGES)
    canonical = URL + ("/" if slug == "index" else f"/{slug}")
    full = "Learn PHP" if slug == "index" else f"{title} | Learn PHP"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{URL}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#5f63a6">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}styles.css">{head_extra}
</head>
<body class="p-{slug}">
<a class="skip" href="#main">Skip to main content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{base or 'index.html'}"><span aria-hidden="true">&lt;?</span>Learn PHP</a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="main" tabindex="-1">
{body}
</main>
<footer><div class="wrap"><p>Learn PHP. MIT License. <a href="{REPO}">Source on GitHub</a></p></div></footer>
</body>
</html>
"""


def head(num, title, lede):
    return f'<section class="head"><div class="wrap"><h1><span class="num" aria-hidden="true">{num}</span>{title}</h1><p>{lede}</p></div></section>'


def table(rows):
    body = "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in rows)
    return f'<table class="info"><tbody>{body}</tbody></table>'


def home():
    hello_src, hello_out = read("hello")
    tiles = [
        ("features", "PDO", "Features", f"{len(FEATURES)} of them: open source, cross-platform, databases"),
        ("syntax", "$x;", "Syntax", "Tags, echo, semicolons, $variables"),
        ("benefits", "&lt;?", "Benefits", f"{len(BENEFITS)} reasons: easy, flexible, scalable"),
        ("examples", "[ ]", "Examples", f"{len(EXAMPLES)} programs: dates, forms, loops"),
        ("contact", "?&gt;", "Ask us", "Questions and topic ideas"),
    ]
    t = "".join(
        f'<li><a class="tile t-{s}" href="{s}.html"><b>{n}</b><strong>{label}</strong><small>{sub}</small></a></li>'
        for s, n, label, sub in tiles)
    return f"""<section class="hero"><div class="wrap">
<h1>PHP runs on the server. <em>You get the result.</em></h1>
<div class="flow" role="img" aria-label="The file hello.php contains &lt;?php echo &quot;Hello, World!&quot;; PHP runs it on the server. The browser receives the text Hello, World!">
<div class="file"><span class="cap">hello.php</span><code>{highlight(hello_src)}</code></div>
<div class="engine"><span>PHP runs</span></div>
<div class="got"><span class="cap">browser gets</span><code>{html.escape(hello_out)}</code></div>
</div>
<ul class="tiles">{t}</ul>
</div></section>
<section class="band"><div class="wrap prose">
<h2>The browser never sees your code</h2>
<p>PHP is a server-side scripting language for the web. The server runs the file and sends back what it printed: here <code>Hello, World!</code>, without the <code>echo</code> line that made it.</p>
<p>PHP originally stood for Personal Home Page. Today the name means "PHP: Hypertext Preprocessor". Rasmus Lerdorf created it in 1994.</p>
{code("hello")}
</div></section>"""


FORM = f"""<section class="band"><div class="wrap narrow">
<p>This site has no server behind it, so your message is sent as a public issue on GitHub. You need a GitHub account, and you press the final submit button there. Do not include private details.</p>
<div class="notice" id="status" role="status" hidden></div>
<form id="ask" action="{REPO}/issues/new" method="get" target="_blank" rel="noopener" novalidate>
<div class="field"><label for="title">Subject</label><input id="title" name="title" type="text" maxlength="120" required aria-describedby="title-err"><p class="err" id="title-err" hidden>Add a subject.</p></div>
<div class="field"><label for="body">Message</label><textarea id="body" name="body" rows="6" maxlength="4000" required aria-describedby="body-err"></textarea><p class="err" id="body-err" hidden>Write at least 10 characters.</p></div>
<button class="btn" type="submit">Continue on GitHub</button>
</form>
<p><a class="plain" href="{REPO}/issues">Read the issues others have opened</a></p>
</div></section>
<script src="contact.js" defer></script>"""


def build():
    SITE.mkdir(exist_ok=True)
    pages = {
        "index": ("Learn PHP", "A short, runnable introduction to PHP: features, syntax, benefits and examples.", home()),
        "features": ("Features", "Seven features that explain why PHP is still everywhere.",
                     head("01", "Features of PHP", "Seven things that explain why PHP is still everywhere.")
                     + f'<section class="band"><div class="wrap">{table(FEATURES)}</div></section>'),
        "syntax": ("Syntax", "PHP tags, echo, variables and three rules to remember.",
                   head("02", "Basic Syntax of PHP", "PHP code runs on the server, and the browser receives plain HTML.")
                   + f"""<section class="band"><div class="wrap prose"><h2>A first script</h2><p>Here is a simple PHP script:</p>{code("hello")}
<p>PHP scripts are enclosed in <code>&lt;?php</code> and <code>?&gt;</code> tags. The <code>echo</code> statement is used to output text to the browser. A file that contains only PHP may leave the closing tag off.</p>
<h2>Three rules to remember</h2><ol>{"".join(f"<li>{r}</li>" for r in RULES)}</ol>
<h2>Why did my browser download the .php file?</h2>
<p>Because nothing ran it. A server without PHP treats <code>index.php</code> as any other file and sends the source as it is, and the browser usually offers to save it (or shows the source). Run the file through PHP (for a quick local test, <code>php -S localhost:8000</code> in its folder) or host it somewhere that runs PHP. Hosts that serve only static files cannot.</p></div></section>"""),
        "benefits": ("Benefits", "Five reasons people choose PHP for the web.",
                     head("03", "Benefits of Using PHP", "Five reasons people choose it for the web.")
                     + f'<section class="band"><div class="wrap">{table(BENEFITS)}</div></section>'),
        "examples": ("Examples", "Three small PHP programs and their recorded output.",
                     head("04", "PHP Examples and Use Cases", "Each program is shown with the output recorded from running it with the <code>php</code> command.")
                     + '<section class="band"><div class="wrap prose">'
                     + "".join(f"<h2>{i}. {t}</h2><p>{d}</p>{code(n)}" for i, (n, t, d) in enumerate(EXAMPLES, 1))
                     + "</div></section>"),
        "contact": ("Contact", "Ask a question about PHP or suggest a topic.",
                    head("05", "Contact Us", "Ask a question or suggest a topic. Both fields are required.") + FORM),
    }
    for slug, (title, desc, body) in pages.items():
        (SITE / f"{slug}.html").write_text(page(slug, title, desc, body), "utf-8", newline="\n")
    # A 404 is served at any depth, so it alone uses root paths.
    (SITE / "404.html").write_text(page("404", "Page not found", "That page does not exist.",
        head("404", "Page not found", "That page does not exist. Like a missing include, it was looked for and not found.")
        + '<section class="band"><div class="wrap"><a class="btn" href="/">Back to the home page</a></div></section>', base="/"), "utf-8", newline="\n")


if __name__ == "__main__":
    build()
