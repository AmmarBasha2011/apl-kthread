"""مولّد تلقائياً — مكتبة kthread لـ APL.

مكتبة kthread للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kthread، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KTHREAD_FUNCS = {
    "كثريد_K_ثريد": "kthread.KThread",
    "كثريد_K_ثريد_تيرمينات": "kthread.KThread.terminate",
    "كثريد_K_ثريد_ريس_يكسك": "kthread.KThread.raise_exc",
    "كثريد_K_ثريد_كيل": "kthread.KThread.kill",
    "كثريد_K_ثريد_يكسيت": "kthread.KThread.exit",
}

KTHREAD_CONSTS = {
}

IMPORT_MODULES = ['kthread']
IMPORT_CHECK = r"(?<![\w.])(?:kthread)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KTHREAD_HELP = [
    "# kthread - مكتبة kthread للغة APL",
]

_KTHREAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kthread_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KTHREAD_CONSTS:
        return KTHREAD_CONSTS[word]
    if word in KTHREAD_FUNCS:
        return KTHREAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KTHREAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KTHREAD_TOKEN.sub(_kthread_replace, text)
