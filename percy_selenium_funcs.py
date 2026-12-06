"""مولّد تلقائياً — مكتبة percy_selenium لـ APL.

مكتبة percy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية percy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERCY_SELENIUM_FUNCS = {
    "بيرسي_استثناء_ونسوبورتيد_ويب_دريفير_استثناء": "percy.exception.UnsupportedWebDriverException",
    "بيرسي_بيرسي_سكرينشوت": "percy.percy_screenshot",
    "بيرسي_بيرسي_سنابشوت": "percy.percySnapshot",
    "بيرسي_دريفير_ميتاداتا_دريفير_ميتا_بيانات": "percy.driver_metadata.DriverMetaData",
    "بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "percy.cache.Cache",
    "بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_تشيك_أنواع": "percy.cache.Cache.check_types",
    "بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة": "percy.cache.Cache.get_cache",
    "بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط_ذاكرة_مؤقتة": "percy.cache.Cache.set_cache",
    "بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كلينوب_ذاكرة_مؤقتة": "percy.cache.Cache.cleanup_cache",
    "بيرسي_روبوت_ليبراري_بيرسي_ليبراري": "percy.robot_library.PercyLibrary",
    "بيرسي_روبوت_ليبراري_بيرسي_ليبراري_إنشاء_بيرسي_ريجيون_كيورد": "percy.robot_library.PercyLibrary.create_percy_region_keyword",
    "بيرسي_روبوت_ليبراري_بيرسي_ليبراري_بيرسي_سكرينشوت_كيورد": "percy.robot_library.PercyLibrary.percy_screenshot_keyword",
    "بيرسي_روبوت_ليبراري_بيرسي_ليبراري_بيرسي_سنابشوت_كيورد": "percy.robot_library.PercyLibrary.percy_snapshot_keyword",
    "بيرسي_روبوت_ليبراري_بيرسي_ليبراري_بيرسي_هل_رونينج_كيورد": "percy.robot_library.PercyLibrary.percy_is_running_keyword",
    "بيرسي_سنابشوت_إنشاء_ريجيون": "percy.snapshot.create_region",
    "بيرسي_سنابشوت_بروسيس_فرام": "percy.snapshot.process_frame",
    "بيرسي_سنابشوت_بروسيس_فرام_تري": "percy.snapshot.process_frame_tree",
    "بيرسي_سنابشوت_بيرسي_اوتومات_سكرينشوت": "percy.snapshot.percy_automate_screenshot",
    "بيرسي_سنابشوت_بيرسي_سنابشوت": "percy.snapshot.percy_snapshot",
    "بيرسي_سنابشوت_بيرسي_كونتيكست_لوست": "percy.snapshot.PercyContextLost",
    "بيرسي_سنابشوت_تشانج_نافذة_ديمينسيون_اند_انتظار": "percy.snapshot.change_window_dimension_and_wait",
    "بيرسي_سنابشوت_جلب_ريسبونسيف_ويدثس": "percy.snapshot.get_responsive_widths",
    "بيرسي_سنابشوت_جلب_سيرياليزيد_دوم": "percy.snapshot.get_serialized_dom",
    "بيرسي_سنابشوت_جلب_وريجين": "percy.snapshot.get_origin",
    "بيرسي_سنابشوت_جلب_يليمينت_يدس": "percy.snapshot.get_element_ids",
    "بيرسي_سنابشوت_ريسولف_أقصى_فرام_ديبث": "percy.snapshot.resolve_max_frame_depth",
    "بيرسي_سنابشوت_ريسولف_يجنور_سيليكتورس": "percy.snapshot.resolve_ignore_selectors",
    "بيرسي_سنابشوت_سجل": "percy.snapshot.log",
    "بيرسي_سنابشوت_قيّد_فرام_ديبث": "percy.snapshot.clamp_frame_depth",
    "بيرسي_سنابشوت_كابتور_ريسبونسيف_دوم": "percy.snapshot.capture_responsive_dom",
    "بيرسي_سنابشوت_نورماليز_يجنور_سيليكتورس": "percy.snapshot.normalize_ignore_selectors",
    "بيرسي_سنابشوت_هل_ريسبونسيف_سنابشوت_كابتور": "percy.snapshot.is_responsive_snapshot_capture",
    "بيرسي_سنابشوت_هل_ونسوبورتيد_يفرام_سرك": "percy.snapshot.is_unsupported_iframe_src",
    "بيرسي_سنابشوت_يفرام_كونتيكست": "percy.snapshot.iframe_context",
    "بيرسي_سنابشوت_يكسبوس_كلوسيد_شادو_روتس": "percy.snapshot.expose_closed_shadow_roots",
    "بيرسي_سنابشوت_ينوميرات_يفراميس_سكريبت": "percy.snapshot.enumerate_iframes_script",
}

PERCY_SELENIUM_CONSTS = {
    "بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_CACHE_مهلة": "percy.cache.Cache.CACHE_TIMEOUT",
    "بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مهلة_KEY": "percy.cache.Cache.TIMEOUT_KEY",
    "بيرسي_روبوت_ليبراري_ROBOT_افيلابل": "percy.robot_library.ROBOT_AVAILABLE",
    "بيرسي_روبوت_ليبراري_SDK_فيرسيون": "percy.robot_library.SDK_VERSION",
    "بيرسي_روبوت_ليبراري_بيرسي_ليبراري_ROBOT_AUTO_كيوردس": "percy.robot_library.PercyLibrary.ROBOT_AUTO_KEYWORDS",
    "بيرسي_روبوت_ليبراري_بيرسي_ليبراري_ROBOT_ليبراري_SCOPE": "percy.robot_library.PercyLibrary.ROBOT_LIBRARY_SCOPE",
    "بيرسي_روبوت_ليبراري_سيلينيوم_فيرسيون": "percy.robot_library.SELENIUM_VERSION",
    "بيرسي_سنابشوت_CDP_سوبورت_سيلينيوم": "percy.snapshot.CDP_SUPPORT_SELENIUM",
    "بيرسي_سنابشوت_HARD_MAX_FRAME_DEPTH": "percy.snapshot.HARD_MAX_FRAME_DEPTH",
    "بيرسي_سنابشوت_LABEL": "percy.snapshot.LABEL",
    "بيرسي_سنابشوت_PERCY_CLI_API": "percy.snapshot.PERCY_CLI_API",
    "بيرسي_سنابشوت_PERCY_DEBUG": "percy.snapshot.PERCY_DEBUG",
    "بيرسي_سنابشوت_PERCY_ريسبونسيف_كابتور_MIN_هيغت": "percy.snapshot.PERCY_RESPONSIVE_CAPTURE_MIN_HEIGHT",
    "بيرسي_سنابشوت_PERCY_ريسبونسيف_كابتور_ريلود_PAGE": "percy.snapshot.PERCY_RESPONSIVE_CAPTURE_RELOAD_PAGE",
    "بيرسي_سنابشوت_SDK_فيرسيون": "percy.snapshot.SDK_VERSION",
    "بيرسي_سنابشوت_افتراضي_MAX_FRAME_DEPTH": "percy.snapshot.DEFAULT_MAX_FRAME_DEPTH",
    "بيرسي_سنابشوت_ريسيز_سيتل_ثوانٍ": "percy.snapshot.RESIZE_SETTLE_SECONDS",
    "بيرسي_سنابشوت_سيلينيوم_فيرسيون": "percy.snapshot.SELENIUM_VERSION",
    "بيرسي_سنابشوت_كلينت_INFO": "percy.snapshot.CLIENT_INFO",
}

IMPORT_MODULES = ['percy', 'percy.cache', 'percy.driver_metadata', 'percy.exception', 'percy.robot_library', 'percy.snapshot']
IMPORT_CHECK = r"(?<![\w.])(?:percy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERCY_SELENIUM_HELP = [
    "# percy_selenium - مكتبة percy للغة APL",
]

_PERCY_SELENIUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _percy_selenium_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERCY_SELENIUM_CONSTS:
        return PERCY_SELENIUM_CONSTS[word]
    if word in PERCY_SELENIUM_FUNCS:
        return PERCY_SELENIUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERCY_SELENIUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERCY_SELENIUM_TOKEN.sub(_percy_selenium_replace, text)
