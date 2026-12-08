"""مولّد تلقائياً — مكتبة sentences لـ APL.

مكتبة sentences للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sentences، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SENTENCES_FUNCS = {
    "سينتينسيس_بارا_سبليتير_قسّم_نص_إلى_باراجرافس": "sentences.para_splitter.split_text_to_paragraphs",
    "سينتينسيس_بارا_سبليتير_قسّم_ينتو_باراجرافس": "sentences.para_splitter.split_into_paragraphs",
    "سينتينسيس_توكين_رانجيس_جلب_توكين_رانجيس": "sentences.token_ranges.get_token_ranges",
    "سينتينسيس_توكين_رانجيس_فاليدات_توكين_رانجيس": "sentences.token_ranges.validate_token_ranges",
    "سينتينسيس_سينتينك_سبليتير_قسّم_نص_إلى_سينتينسيس": "sentences.sentence_splitter.split_text_to_sentences",
}

SENTENCES_CONSTS = {
}

IMPORT_MODULES = ['sentences', 'sentences.para_splitter', 'sentences.sentence_splitter', 'sentences.token_ranges']
IMPORT_CHECK = r"(?<![\w.])(?:sentences)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SENTENCES_HELP = [
    "# sentences - مكتبة sentences للغة APL",
]

_SENTENCES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sentences_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SENTENCES_CONSTS:
        return SENTENCES_CONSTS[word]
    if word in SENTENCES_FUNCS:
        return SENTENCES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SENTENCES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SENTENCES_TOKEN.sub(_sentences_replace, text)
