"""مولّد تلقائياً — مكتبة click_help_colors لـ APL.

مكتبة click_help_colors للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية click_help_colors، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLICK_HELP_COLORS_FUNCS = {
    "كليك_هيلب_كولورس_ديكوراتورس_فيرسيون_خيار": "click_help_colors.decorators.version_option",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_جمّع": "click_help_colors.core.HelpColorsGroup",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_جمّع_جمّع": "click_help_colors.core.HelpColorsGroup.group",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_جمّع_كوماند": "click_help_colors.core.HelpColorsGroup.command",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_فورماتير": "click_help_colors.core.HelpColorsFormatter",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_فورماتير_اكتب_دل": "click_help_colors.core.HelpColorsFormatter.write_dl",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_فورماتير_اكتب_هيدينج": "click_help_colors.core.HelpColorsFormatter.write_heading",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_فورماتير_اكتب_وساج": "click_help_colors.core.HelpColorsFormatter.write_usage",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_كوماند": "click_help_colors.core.HelpColorsCommand",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_مولتي_كوماند": "click_help_colors.core.HelpColorsMultiCommand",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_مولتي_كوماند_ريسولف_كوماند": "click_help_colors.core.HelpColorsMultiCommand.resolve_command",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_ميكسين": "click_help_colors.core.HelpColorsMixin",
    "كليك_هيلب_كولورس_كور_هيلب_كولورس_ميكسين_جلب_هيلب": "click_help_colors.core.HelpColorsMixin.get_help",
    "كليك_هيلب_كولورس_وتيلس_هيلب_كولورس_استثناء": "click_help_colors.utils.HelpColorsException",
}

CLICK_HELP_COLORS_CONSTS = {
}

IMPORT_MODULES = ['click_help_colors', 'click_help_colors.core', 'click_help_colors.decorators', 'click_help_colors.utils']
IMPORT_CHECK = r"(?<![\w.])(?:click_help_colors)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLICK_HELP_COLORS_HELP = [
    "# click_help_colors - مكتبة click_help_colors للغة APL",
]

_CLICK_HELP_COLORS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _click_help_colors_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLICK_HELP_COLORS_CONSTS:
        return CLICK_HELP_COLORS_CONSTS[word]
    if word in CLICK_HELP_COLORS_FUNCS:
        return CLICK_HELP_COLORS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLICK_HELP_COLORS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLICK_HELP_COLORS_TOKEN.sub(_click_help_colors_replace, text)
