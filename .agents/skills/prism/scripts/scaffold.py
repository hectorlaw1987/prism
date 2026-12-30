"""Create an editable, local PRISM HTML shell from approved repository assets."""
import argparse
from html import escape
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[4]
DECKS = {"S01": "mu-vs-sk-hynix", "S02": "private-wealth", "S06": "voo-vs-rsp"}
FONTS = {
    "en": "system-ui, sans-serif",
    "zh-Hant": '"Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif',
    "zh-Hant-HK": '"PingFang HK", "Noto Sans HK", "Noto Sans TC", sans-serif',
    "zh-Hans": '"Noto Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif',
}
LABELS = {
    "en": ("Skip to slides", "Contents", "Slide navigation", "Previous", "Next", "Light theme", "Slide"),
    "zh-Hant": ("跳到簡報內容", "簡報目錄", "簡報導覽", "上一頁", "下一頁", "淺色", "第"),
    "zh-Hant-HK": ("跳到簡報內容", "簡報目錄", "簡報導覽", "上一頁", "下一頁", "淺色", "第"),
    "zh-Hans": ("跳到演示内容", "演示目录", "幻灯片导航", "上一页", "下一页", "浅色", "第"),
}


def markup(title, language, style, theme, count):
    skip, contents, navigation, previous, following, light, page = LABELS[language]
    jumps = []
    slides = []
    for number in range(1, count + 1):
        heading = "h1" if number == 1 else "h2"
        jumps.append(f'<a href="#slide-{number}" aria-label="{page} {number}">{number}</a>')
        slides.append(f"""    <section class="slide" id="slide-{number}" aria-labelledby="title-{number}">
      <header class="mast">{style}</header>
      <{heading} id="title-{number}" tabindex="-1">PRISM HEADING {number}</{heading}>
      <p data-prism-placeholder>PRISM BODY {number}</p>
      <footer class="slide-foot"><span class="folio">{number:02d} / {count:02d}</span></footer>
    </section>""")

    return f"""<!doctype html>
<html lang="{language}" data-theme="{theme}" data-prism-style="{style}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <link rel="icon" href="data:,">
  <link rel="stylesheet" href="tokens.css">
  <link rel="stylesheet" href="shell.css">
  <link rel="stylesheet" href="presentation.css">
  <script src="presentation.js" defer></script>
</head>
<body>
  <a class="skip" href="#deck">{skip}</a>
  <nav class="static-nav" aria-label="{contents}">{" ".join(jumps)}</nav>
  <main class="deck" id="deck" tabindex="-1">
{chr(10).join(slides)}
  </main>
  <nav class="controls" aria-label="{navigation}" hidden>
    <div>
      <button type="button" id="prev">{previous}</button>
      <button type="button" id="next">{following}</button>
    </div>
    <div class="controls-index">{" ".join(jumps)}</div>
    <div>
      <span id="position" aria-live="polite" aria-atomic="true">01 / {count:02d}</span>
      <button type="button" id="theme" aria-pressed="{str(theme == 'light').lower()}">{light}</button>
    </div>
  </nav>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--style", choices=DECKS, required=True)
    parser.add_argument("--lang", choices=FONTS, required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--slides", type=int, required=True)
    args = parser.parse_args()
    if args.slides < 1 or not args.title.strip():
        parser.error("Provide a positive slide count and a nonempty title.")
    if args.destination.exists():
        parser.error("Choose a new output directory.")

    examples = ROOT / "examples"
    style_tokens = examples / DECKS[args.style] / "tokens.css"
    shell = examples / "private-wealth" / "shell.css"
    navigation = examples / "voo-vs-rsp" / "presentation.js"
    if not all(path.is_file() for path in (style_tokens, shell, navigation)):
        parser.error("Run from a PRISM checkout with the accepted examples.")
    args.destination.mkdir(parents=True)
    for source in (style_tokens, shell, navigation):
        copyfile(source, args.destination / source.name)
    theme = "light" if args.style == "S02" else "dark"
    (args.destination / "index.html").write_text(
        markup(args.title, args.lang, args.style, theme, args.slides), encoding="utf-8"
    )
    (args.destination / "presentation.css").write_text(
        f':root[lang="{args.lang}"][data-prism-style] {{ --font-text: {FONTS[args.lang]}; }}\n'
        ".slide { padding: clamp(1rem, 5cqw, 4rem); gap: clamp(.75rem, 1.8cqw, 1.5rem); }\n"
        ".slide h1, .slide h2 { font-size: clamp(1.9rem, 4.4cqw, 3.8rem); }\n"
        ".controls .controls-index { min-width: 0; flex-wrap: wrap; justify-content: center; }\n",
        encoding="utf-8",
    )
    (args.destination / ".gitignore").write_text("/evidence/\n", encoding="utf-8")
    print(args.destination.resolve() / "index.html")


if __name__ == "__main__":
    main()
