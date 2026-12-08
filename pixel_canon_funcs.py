"""مولّد تلقائياً — مكتبة pixel_canon لـ APL.

مكتبة pixel_canon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pixel_canon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIXEL_CANON_FUNCS = {
    "بيكسيل_كانون_باكيندس_نومبي_باكيند_كونفيرت_نومبي": "pixel_canon.backends.numpy_backend.convert_numpy",
    "بيكسيل_كانون_كور_اكسيس_ديريكتيون": "pixel_canon.core.AxisDirection",
    "بيكسيل_كانون_كور_تشانيل_فورمات": "pixel_canon.core.ChannelFormat",
    "بيكسيل_كانون_كور_ميموري_وردير": "pixel_canon.core.MemoryOrder",
    "بيكسيل_كانون_كور_يماج_اكسيس": "pixel_canon.core.ImageAxis",
    "بيكسيل_كانون_كور_يماج_لياوت": "pixel_canon.core.ImageLayout",
    "بيكسيل_كانون_كومون_كومون_لياوتس": "pixel_canon.common.CommonLayouts",
    "بيكسيل_كانون_وتيلس_ار_لياوتس_ميموري_يكويفالينت": "pixel_canon.utils.are_layouts_memory_equivalent",
    "بيكسيل_كانون_وتيلس_جلب_سبيد_وردير": "pixel_canon.utils.get_speed_order",
}

PIXEL_CANON_CONSTS = {
    "بيكسيل_كانون_كور_تشانيل_فورمات_ALPHA": "pixel_canon.core.ChannelFormat.ALPHA",
    "بيكسيل_كانون_كور_تشانيل_فورمات_BGR": "pixel_canon.core.ChannelFormat.BGR",
    "بيكسيل_كانون_كور_تشانيل_فورمات_BGRA": "pixel_canon.core.ChannelFormat.BGRA",
    "بيكسيل_كانون_كور_تشانيل_فورمات_RGB": "pixel_canon.core.ChannelFormat.RGB",
    "بيكسيل_كانون_كور_تشانيل_فورمات_RGBA": "pixel_canon.core.ChannelFormat.RGBA",
    "بيكسيل_كانون_كور_تشانيل_فورمات_لومينانك": "pixel_canon.core.ChannelFormat.LUMINANCE",
}

IMPORT_MODULES = ['pixel_canon', 'pixel_canon.backends.numpy_backend', 'pixel_canon.common', 'pixel_canon.core', 'pixel_canon.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pixel_canon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIXEL_CANON_HELP = [
    "# pixel_canon - مكتبة pixel_canon للغة APL",
]

_PIXEL_CANON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pixel_canon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIXEL_CANON_CONSTS:
        return PIXEL_CANON_CONSTS[word]
    if word in PIXEL_CANON_FUNCS:
        return PIXEL_CANON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIXEL_CANON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIXEL_CANON_TOKEN.sub(_pixel_canon_replace, text)
