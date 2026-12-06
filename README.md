# مكتبة percy_selenium للغة APL

مكتبة percy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `percy`.

## التثبيت

```
عمار مكتبة تحميل percy_selenium
```

أو من داخل مشروعك:

```apl
استورد percy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `percy`، فلازم تكون متسطبة:

```
pip install percy-selenium
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 36، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيرسي_استثناء_ونسوبورتيد_ويب_دريفير_استثناء` | `percy.exception.UnsupportedWebDriverException` | دالة |
| `بيرسي_بيرسي_سكرينشوت` | `percy.percy_screenshot` | دالة |
| `بيرسي_بيرسي_سنابشوت` | `percy.percySnapshot` | دالة |
| `بيرسي_دريفير_ميتاداتا_دريفير_ميتا_بيانات` | `percy.driver_metadata.DriverMetaData` | دالة |
| `بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة` | `percy.cache.Cache` | دالة |
| `بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_تشيك_أنواع` | `percy.cache.Cache.check_types` | دالة |
| `بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة` | `percy.cache.Cache.get_cache` | دالة |
| `بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط_ذاكرة_مؤقتة` | `percy.cache.Cache.set_cache` | دالة |
| `بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كلينوب_ذاكرة_مؤقتة` | `percy.cache.Cache.cleanup_cache` | دالة |
| `بيرسي_روبوت_ليبراري_بيرسي_ليبراري` | `percy.robot_library.PercyLibrary` | دالة |
| `بيرسي_روبوت_ليبراري_بيرسي_ليبراري_إنشاء_بيرسي_ريجيون_كيورد` | `percy.robot_library.PercyLibrary.create_percy_region_keyword` | دالة |
| `بيرسي_روبوت_ليبراري_بيرسي_ليبراري_بيرسي_سكرينشوت_كيورد` | `percy.robot_library.PercyLibrary.percy_screenshot_keyword` | دالة |
| `بيرسي_روبوت_ليبراري_بيرسي_ليبراري_بيرسي_سنابشوت_كيورد` | `percy.robot_library.PercyLibrary.percy_snapshot_keyword` | دالة |
| `بيرسي_روبوت_ليبراري_بيرسي_ليبراري_بيرسي_هل_رونينج_كيورد` | `percy.robot_library.PercyLibrary.percy_is_running_keyword` | دالة |
| `بيرسي_سنابشوت_إنشاء_ريجيون` | `percy.snapshot.create_region` | دالة |
| `بيرسي_سنابشوت_بروسيس_فرام` | `percy.snapshot.process_frame` | دالة |
| `بيرسي_سنابشوت_بروسيس_فرام_تري` | `percy.snapshot.process_frame_tree` | دالة |
| `بيرسي_سنابشوت_بيرسي_اوتومات_سكرينشوت` | `percy.snapshot.percy_automate_screenshot` | دالة |
| `بيرسي_سنابشوت_بيرسي_سنابشوت` | `percy.snapshot.percy_snapshot` | دالة |
| `بيرسي_سنابشوت_بيرسي_كونتيكست_لوست` | `percy.snapshot.PercyContextLost` | دالة |
| `بيرسي_سنابشوت_تشانج_نافذة_ديمينسيون_اند_انتظار` | `percy.snapshot.change_window_dimension_and_wait` | دالة |
| `بيرسي_سنابشوت_جلب_ريسبونسيف_ويدثس` | `percy.snapshot.get_responsive_widths` | دالة |
| `بيرسي_سنابشوت_جلب_سيرياليزيد_دوم` | `percy.snapshot.get_serialized_dom` | دالة |
| `بيرسي_سنابشوت_جلب_وريجين` | `percy.snapshot.get_origin` | دالة |
| `بيرسي_سنابشوت_جلب_يليمينت_يدس` | `percy.snapshot.get_element_ids` | دالة |
| `بيرسي_سنابشوت_ريسولف_أقصى_فرام_ديبث` | `percy.snapshot.resolve_max_frame_depth` | دالة |
| `بيرسي_سنابشوت_ريسولف_يجنور_سيليكتورس` | `percy.snapshot.resolve_ignore_selectors` | دالة |
| `بيرسي_سنابشوت_سجل` | `percy.snapshot.log` | دالة |
| `بيرسي_سنابشوت_قيّد_فرام_ديبث` | `percy.snapshot.clamp_frame_depth` | دالة |
| `بيرسي_سنابشوت_كابتور_ريسبونسيف_دوم` | `percy.snapshot.capture_responsive_dom` | دالة |
| `بيرسي_سنابشوت_نورماليز_يجنور_سيليكتورس` | `percy.snapshot.normalize_ignore_selectors` | دالة |
| `بيرسي_سنابشوت_هل_ريسبونسيف_سنابشوت_كابتور` | `percy.snapshot.is_responsive_snapshot_capture` | دالة |
| `بيرسي_سنابشوت_هل_ونسوبورتيد_يفرام_سرك` | `percy.snapshot.is_unsupported_iframe_src` | دالة |
| `بيرسي_سنابشوت_يفرام_كونتيكست` | `percy.snapshot.iframe_context` | دالة |
| `بيرسي_سنابشوت_يكسبوس_كلوسيد_شادو_روتس` | `percy.snapshot.expose_closed_shadow_roots` | دالة |
| `بيرسي_سنابشوت_ينوميرات_يفراميس_سكريبت` | `percy.snapshot.enumerate_iframes_script` | دالة |
| `بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_CACHE_مهلة` | `percy.cache.Cache.CACHE_TIMEOUT` | ثابت |
| `بيرسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مهلة_KEY` | `percy.cache.Cache.TIMEOUT_KEY` | ثابت |
| `بيرسي_روبوت_ليبراري_ROBOT_افيلابل` | `percy.robot_library.ROBOT_AVAILABLE` | ثابت |
| `بيرسي_روبوت_ليبراري_SDK_فيرسيون` | `percy.robot_library.SDK_VERSION` | ثابت |
| `بيرسي_روبوت_ليبراري_بيرسي_ليبراري_ROBOT_AUTO_كيوردس` | `percy.robot_library.PercyLibrary.ROBOT_AUTO_KEYWORDS` | ثابت |
| `بيرسي_روبوت_ليبراري_بيرسي_ليبراري_ROBOT_ليبراري_SCOPE` | `percy.robot_library.PercyLibrary.ROBOT_LIBRARY_SCOPE` | ثابت |
| `بيرسي_روبوت_ليبراري_سيلينيوم_فيرسيون` | `percy.robot_library.SELENIUM_VERSION` | ثابت |
| `بيرسي_سنابشوت_CDP_سوبورت_سيلينيوم` | `percy.snapshot.CDP_SUPPORT_SELENIUM` | ثابت |
| `بيرسي_سنابشوت_HARD_MAX_FRAME_DEPTH` | `percy.snapshot.HARD_MAX_FRAME_DEPTH` | ثابت |
| `بيرسي_سنابشوت_LABEL` | `percy.snapshot.LABEL` | ثابت |
| `بيرسي_سنابشوت_PERCY_CLI_API` | `percy.snapshot.PERCY_CLI_API` | ثابت |
| `بيرسي_سنابشوت_PERCY_DEBUG` | `percy.snapshot.PERCY_DEBUG` | ثابت |
| `بيرسي_سنابشوت_PERCY_ريسبونسيف_كابتور_MIN_هيغت` | `percy.snapshot.PERCY_RESPONSIVE_CAPTURE_MIN_HEIGHT` | ثابت |
| `بيرسي_سنابشوت_PERCY_ريسبونسيف_كابتور_ريلود_PAGE` | `percy.snapshot.PERCY_RESPONSIVE_CAPTURE_RELOAD_PAGE` | ثابت |
| `بيرسي_سنابشوت_SDK_فيرسيون` | `percy.snapshot.SDK_VERSION` | ثابت |
| `بيرسي_سنابشوت_افتراضي_MAX_FRAME_DEPTH` | `percy.snapshot.DEFAULT_MAX_FRAME_DEPTH` | ثابت |
| `بيرسي_سنابشوت_ريسيز_سيتل_ثوانٍ` | `percy.snapshot.RESIZE_SETTLE_SECONDS` | ثابت |
| `بيرسي_سنابشوت_سيلينيوم_فيرسيون` | `percy.snapshot.SELENIUM_VERSION` | ثابت |
| `بيرسي_سنابشوت_كلينت_INFO` | `percy.snapshot.CLIENT_INFO` | ثابت |
