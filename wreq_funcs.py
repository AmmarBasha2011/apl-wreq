"""مولّد تلقائياً — مكتبة wreq لـ APL.

مكتبة wreq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wreq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WREQ_FUNCS = {
    "وريق_وريق_احذف": "wreq.wreq.delete",
    "وريق_وريق_باتش": "wreq.wreq.patch",
    "وريق_وريق_بوت": "wreq.wreq.put",
    "وريق_وريق_بوست": "wreq.wreq.post",
    "وريق_وريق_تراك": "wreq.wreq.trace",
    "وريق_وريق_جلب": "wreq.wreq.get",
    "وريق_وريق_خيارات": "wreq.wreq.options",
    "وريق_وريق_رأس": "wreq.wreq.head",
    "وريق_وريق_ريكويست": "wreq.wreq.request",
    "وريق_وريق_ويبسوكيت": "wreq.wreq.websocket",
}

WREQ_CONSTS = {
}

IMPORT_MODULES = ['blocking', 'exceptions', 'wreq', 'wreq.wreq']
IMPORT_CHECK = r"(?<![\w.])(?:wreq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WREQ_HELP = [
    "# wreq - مكتبة wreq للغة APL",
]

_WREQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wreq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WREQ_CONSTS:
        return WREQ_CONSTS[word]
    if word in WREQ_FUNCS:
        return WREQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WREQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WREQ_TOKEN.sub(_wreq_replace, text)
