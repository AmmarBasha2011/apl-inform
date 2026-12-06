"""مولّد تلقائياً — مكتبة inform لـ APL.

مكتبة inform للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inform، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFORM_FUNCS = {
    "ينفورم_ينفورم_أضف_كولبريت": "inform.inform.add_culprit",
    "ينفورم_ينفورم_ا": "inform.inform.aaa",
    "ينفورم_ينفورم_اربط": "inform.inform.join",
    "ينفورم_ينفورم_اربط_كولبريت": "inform.inform.join_culprit",
    "ينفورم_ينفورم_ب": "inform.inform.ppp",
    "ينفورم_ينفورم_بار": "inform.inform.bar",
    "ينفورم_ينفورم_بار_ريندير": "inform.inform.bar.render",
    "ينفورم_ينفورم_بارس_مدى": "inform.inform.parse_range",
    "ينفورم_ينفورم_بروجريس_بار": "inform.inform.ProgressBar",
    "ينفورم_ينفورم_بروجريس_بار_دراو": "inform.inform.ProgressBar.draw",
    "ينفورم_ينفورم_بروجريس_بار_دون": "inform.inform.ProgressBar.done",
    "ينفورم_ينفورم_بروجريس_بار_وفيريد_ليميتس": "inform.inform.ProgressBar.override_limits",
    "ينفورم_ينفورم_بروجريس_بار_يسكاب": "inform.inform.ProgressBar.escape",
    "ينفورم_ينفورم_بلورال": "inform.inform.plural",
    "ينفورم_ينفورم_بلورال_فورمات": "inform.inform.plural.format",
    "ينفورم_ينفورم_تروث": "inform.inform.truth",
    "ينفورم_ينفورم_تروث_فورمات": "inform.inform.truth.format",
    "ينفورم_ينفورم_تري": "inform.inform.tree",
    "ينفورم_ينفورم_تسجيل_ذاكرة_مؤقتة": "inform.inform.LoggingCache",
    "ينفورم_ينفورم_تسجيل_ذاكرة_مؤقتة_أغلق": "inform.inform.LoggingCache.close",
    "ينفورم_ينفورم_تسجيل_ذاكرة_مؤقتة_افتح": "inform.inform.LoggingCache.open",
    "ينفورم_ينفورم_تسجيل_ذاكرة_مؤقتة_اكتب": "inform.inform.LoggingCache.write",
    "ينفورم_ينفورم_تسجيل_ذاكرة_مؤقتة_درين": "inform.inform.LoggingCache.drain",
    "ينفورم_ينفورم_تسجيل_ذاكرة_مؤقتة_فلوش": "inform.inform.LoggingCache.flush",
    "ينفورم_ينفورم_تيتل_كاس": "inform.inform.title_case",
    "ينفورم_ينفورم_تيرمينات": "inform.inform.terminate",
    "ينفورم_ينفورم_تيرمينات_يف_يرورس": "inform.inform.terminate_if_errors",
    "ينفورم_ينفورم_جلب_بروج_اسم": "inform.inform.get_prog_name",
    "ينفورم_ينفورم_جلب_تاريخ_ووقت": "inform.inform.get_datetime",
    "ينفورم_ينفورم_جلب_كولبريت": "inform.inform.get_culprit",
    "ينفورم_ينفورم_جلب_ينفورمير": "inform.inform.get_informer",
    "ينفورم_ينفورم_خطأ": "inform.inform.Error",
    "ينفورم_ينفورم_خطأ_تيرمينات": "inform.inform.Error.terminate",
    "ينفورم_ينفورم_خطأ_جلب_كوديسيل": "inform.inform.Error.get_codicil",
    "ينفورم_ينفورم_خطأ_جلب_كولبريت": "inform.inform.Error.get_culprit",
    "ينفورم_ينفورم_خطأ_جلب_ميساج": "inform.inform.Error.get_message",
    "ينفورم_ينفورم_خطأ_ريبورت": "inform.inform.Error.report",
    "ينفورم_ينفورم_خطأ_ريريس": "inform.inform.Error.reraise",
    "ينفورم_ينفورم_خطأ_ريندير": "inform.inform.Error.render",
    "ينفورم_ينفورم_د": "inform.inform.ddd",
    "ينفورم_ينفورم_دون": "inform.inform.done",
    "ينفورم_ينفورم_ديد_ياو_متوسط": "inform.inform.did_you_mean",
    "ينفورم_ينفورم_ديدينت": "inform.inform.dedent",
    "ينفورم_ينفورم_ريندير": "inform.inform.render",
    "ينفورم_ينفورم_ريندير_بار": "inform.inform.render_bar",
    "ينفورم_ينفورم_س": "inform.inform.sss",
    "ينفورم_ينفورم_ضبط_كولبريت": "inform.inform.set_culprit",
    "ينفورم_ينفورم_ضبط_ينفورمير": "inform.inform.set_informer",
    "ينفورم_ينفورم_ف": "inform.inform.vvv",
    "ينفورم_ينفورم_فمت": "inform.inform.fmt",
    "ينفورم_ينفورم_فورمات_مدى": "inform.inform.format_range",
    "ينفورم_ينفورم_فول_إيقاف": "inform.inform.full_stop",
    "ينفورم_ينفورم_ك": "inform.inform.ccc",
    "ينفورم_ينفورم_كول": "inform.inform.cull",
    "ينفورم_ينفورم_كولور": "inform.inform.Color",
    "ينفورم_ينفورم_كولور_ستريب_كولورس": "inform.inform.Color.strip_colors",
    "ينفورم_ينفورم_كولور_هل_TTY": "inform.inform.Color.isTTY",
    "ينفورم_ينفورم_كولومنس": "inform.inform.columns",
    "ينفورم_ينفورم_كونجوين": "inform.inform.conjoin",
    "ينفورم_ينفورم_معلومات": "inform.inform.Info",
    "ينفورم_ينفورم_معلومات_جلب": "inform.inform.Info.get",
    "ينفورم_ينفورم_معلومات_ريندير": "inform.inform.Info.render",
    "ينفورم_ينفورم_هل_اري": "inform.inform.is_array",
    "ينفورم_ينفورم_هل_كوليكتيون": "inform.inform.is_collection",
    "ينفورم_ينفورم_هل_مابينج": "inform.inform.is_mapping",
    "ينفورم_ينفورم_هل_نص": "inform.inform.is_str",
    "ينفورم_ينفورم_هل_يتيرابل": "inform.inform.is_iterable",
    "ينفورم_ينفورم_وس_خطأ": "inform.inform.os_error",
    "ينفورم_ينفورم_يرورس_اكرويد": "inform.inform.errors_accrued",
    "ينفورم_ينفورم_يندينت": "inform.inform.indent",
    "ينفورم_ينفورم_ينفورم": "inform.inform.Inform",
    "ينفورم_ينفورم_ينفورم_أضف_كولبريت": "inform.inform.Inform.add_culprit",
    "ينفورم_ينفورم_ينفورم_أغلق_لوجفيل": "inform.inform.Inform.close_logfile",
    "ينفورم_ينفورم_ينفورم_اربط_كولبريت": "inform.inform.Inform.join_culprit",
    "ينفورم_ينفورم_ينفورم_تيرمينات": "inform.inform.Inform.terminate",
    "ينفورم_ينفورم_ينفورم_تيرمينات_يف_يرورس": "inform.inform.Inform.terminate_if_errors",
    "ينفورم_ينفورم_ينفورم_جلب_بروج_اسم": "inform.inform.Inform.get_prog_name",
    "ينفورم_ينفورم_ينفورم_جلب_تدفق_معلومات": "inform.inform.Inform.get_stream_info",
    "ينفورم_ينفورم_ينفورم_جلب_كولبريت": "inform.inform.Inform.get_culprit",
    "ينفورم_ينفورم_ينفورم_دون": "inform.inform.Inform.done",
    "ينفورم_ينفورم_ينفورم_ديسكونيكت": "inform.inform.Inform.disconnect",
    "ينفورم_ينفورم_ينفورم_سوبريس_اوتبوت": "inform.inform.Inform.suppress_output",
    "ينفورم_ينفورم_ينفورم_ضبط_تدفق_بوليسي": "inform.inform.Inform.set_stream_policy",
    "ينفورم_ينفورم_ينفورم_ضبط_كولبريت": "inform.inform.Inform.set_culprit",
    "ينفورم_ينفورم_ينفورم_ضبط_لوجفيل": "inform.inform.Inform.set_logfile",
    "ينفورم_ينفورم_ينفورم_فلوش_لوجفيل": "inform.inform.Inform.flush_logfile",
    "ينفورم_ينفورم_ينفورم_يرورس_اكرويد": "inform.inform.Inform.errors_accrued",
    "ينفورم_ينفورم_ينفورمانت_فاكتوري": "inform.inform.InformantFactory",
    "ينفورم_ينفورم_ينفورمانت_فاكتوري_ضبط_فورماتير": "inform.inform.InformantFactory.set_formatter",
}

INFORM_CONSTS = {
    "ينفورم_ينفورم_BAR_CHARS": "inform.inform.BAR_CHARS",
    "ينفورم_ينفورم_NUM_BAR_CHARS": "inform.inform.NUM_BAR_CHARS",
    "ينفورم_ينفورم_نوتيفير": "inform.inform.NOTIFIER",
}

IMPORT_MODULES = ['inform', 'inform.inform']
IMPORT_CHECK = r"(?<![\w.])(?:inform)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFORM_HELP = [
    "# inform - مكتبة inform للغة APL",
]

_INFORM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inform_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFORM_CONSTS:
        return INFORM_CONSTS[word]
    if word in INFORM_FUNCS:
        return INFORM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFORM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFORM_TOKEN.sub(_inform_replace, text)
