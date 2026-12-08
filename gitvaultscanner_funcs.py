"""مولّد تلقائياً — مكتبة gitvaultscanner لـ APL.

مكتبة gitvaultscanner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gitvaultscanner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GITVAULTSCANNER_FUNCS = {
    "جيتفاولتسكانير_كلي_برينت_بانير": "gitvaultscanner.cli.print_banner",
    "جيتفاولتسكانير_كلي_برينت_كونسول_ريسولتس": "gitvaultscanner.cli.print_console_results",
    "جيتفاولتسكانير_كلي_جلب_كل_فيليس": "gitvaultscanner.cli.get_all_files",
    "جيتفاولتسكانير_كلي_ساف_إلى_ملف": "gitvaultscanner.cli.save_to_file",
    "جيتفاولتسكانير_كلي_سكان_لوكال_ديريكتوري": "gitvaultscanner.cli.scan_local_directory",
    "جيتفاولتسكانير_كلي_سكان_ملف": "gitvaultscanner.cli.scan_file",
    "جيتفاولتسكانير_كلي_كلون_ريبو": "gitvaultscanner.cli.clone_repo",
    "جيتفاولتسكانير_كلي_مين": "gitvaultscanner.cli.main",
}

GITVAULTSCANNER_CONSTS = {
}

IMPORT_MODULES = ['gitvaultscanner', 'gitvaultscanner.cli']
IMPORT_CHECK = r"(?<![\w.])(?:gitvaultscanner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GITVAULTSCANNER_HELP = [
    "# gitvaultscanner - مكتبة gitvaultscanner للغة APL",
]

_GITVAULTSCANNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gitvaultscanner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GITVAULTSCANNER_CONSTS:
        return GITVAULTSCANNER_CONSTS[word]
    if word in GITVAULTSCANNER_FUNCS:
        return GITVAULTSCANNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GITVAULTSCANNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GITVAULTSCANNER_TOKEN.sub(_gitvaultscanner_replace, text)
