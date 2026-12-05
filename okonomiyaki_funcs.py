"""مولّد تلقائياً — مكتبة okonomiyaki لـ APL.

مكتبة okonomiyaki للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية okonomiyaki، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OKONOMIYAKI_FUNCS = {
    "وكونومياكي_بلاتفورمس_ابي_افتراضي_ابي": "okonomiyaki.platforms.abi.default_abi",
    "وكونومياكي_بلاتفورمس_ابي_بلاتفورم_ABI": "okonomiyaki.platforms.abi.PlatformABI",
    "وكونومياكي_بلاتفورمس_ابي_بلاتفورم_ABI_بيب_425_تاج_نص": "okonomiyaki.platforms.abi.PlatformABI.pep425_tag_string",
    "وكونومياكي_بلاتفورمس_بلاتفورم_فيلتيرس_بلاتفورم_صفّي": "okonomiyaki.platforms.platform_filters.PlatformFilter",
    "وكونومياكي_بلاتفورمس_بلاتفورم_فيلتيرس_بلاتفورم_صفّي_فروم_ليجاسي_نص": "okonomiyaki.platforms.platform_filters.PlatformFilter.from_legacy_string",
    "وكونومياكي_بلاتفورمس_بلاتفورم_فيلتيرس_بلاتفورم_صفّي_مطابقات": "okonomiyaki.platforms.platform_filters.PlatformFilter.matches",
    "وكونومياكي_بلاتفورمس_بلاتفورم_فيلتيرس_بلاتفورم_لابيل": "okonomiyaki.platforms.platform_filters.PlatformLabel",
    "وكونومياكي_بلاتفورمس_بلاتفورم_فيلتيرس_بلاتفورم_لابيل_مطابقات": "okonomiyaki.platforms.platform_filters.PlatformLabel.matches",
    "وكونومياكي_بلاتفورمس_بلاتفورم_فيلتيرس_بلاتفورم_ليتيرال": "okonomiyaki.platforms.platform_filters.PlatformLiteral",
    "وكونومياكي_بلاتفورمس_بيب_425_كومبوت_ابي_تاج": "okonomiyaki.platforms.pep425.compute_abi_tag",
    "وكونومياكي_بلاتفورمس_بيب_425_كومبوت_بلاتفورم_تاج": "okonomiyaki.platforms.pep425.compute_platform_tag",
    "وكونومياكي_بلاتفورمس_بيب_425_كومبوت_بيثون_تاج": "okonomiyaki.platforms.pep425.compute_python_tag",
    "وكونومياكي_بلاتفورمس_بيثون_يمبليمينتاتيون_بيثون_ABI": "okonomiyaki.platforms.python_implementation.PythonABI",
    "وكونومياكي_بلاتفورمس_بيثون_يمبليمينتاتيون_بيثون_ABI_بيب_425_تاج_نص": "okonomiyaki.platforms.python_implementation.PythonABI.pep425_tag_string",
    "وكونومياكي_بلاتفورمس_بيثون_يمبليمينتاتيون_بيثون_يمبليمينتاتيون": "okonomiyaki.platforms.python_implementation.PythonImplementation",
    "وكونومياكي_بلاتفورمس_بيثون_يمبليمينتاتيون_بيثون_يمبليمينتاتيون_بيب_425_تاج_نص": "okonomiyaki.platforms.python_implementation.PythonImplementation.pep425_tag_string",
    "وكونومياكي_بلاتفورمس_بيثون_يمبليمينتاتيون_بيثون_يمبليمينتاتيون_فروم_رونينج_بيثون": "okonomiyaki.platforms.python_implementation.PythonImplementation.from_running_python",
    "وكونومياكي_بلاتفورمس_بيثون_يمبليمينتاتيون_بيثون_يمبليمينتاتيون_فروم_نص": "okonomiyaki.platforms.python_implementation.PythonImplementation.from_string",
    "وكونومياكي_بلاتفورمس_يبد_بلاتفورم_EPD_بلاتفورم": "okonomiyaki.platforms.epd_platform.EPDPlatform",
    "وكونومياكي_بلاتفورمس_يبد_بلاتفورم_EPD_بلاتفورم_بيب_425_تاج_نص": "okonomiyaki.platforms.epd_platform.EPDPlatform.pep425_tag_string",
    "وكونومياكي_بلاتفورمس_يبد_بلاتفورم_EPD_بلاتفورم_فروم_رونينج_بيثون": "okonomiyaki.platforms.epd_platform.EPDPlatform.from_running_python",
    "وكونومياكي_بلاتفورمس_يبد_بلاتفورم_EPD_بلاتفورم_فروم_رونينج_سيستيم": "okonomiyaki.platforms.epd_platform.EPDPlatform.from_running_system",
    "وكونومياكي_بلاتفورمس_يبد_بلاتفورم_EPD_بلاتفورم_فروم_نص": "okonomiyaki.platforms.epd_platform.EPDPlatform.from_string",
    "وكونومياكي_بلاتفورمس_يبد_بلاتفورم_EPD_بلاتفورم_فروم_يبد_نص": "okonomiyaki.platforms.epd_platform.EPDPlatform.from_epd_string",
    "وكونومياكي_بلاتفورمس_يبد_بلاتفورم_ابليس": "okonomiyaki.platforms.epd_platform.applies",
    "وكونومياكي_بلاتفورمس_يبد_بلاتفورم_بلاتفورم_فاليداتور": "okonomiyaki.platforms.epd_platform.platform_validator",
    "وكونومياكي_فيرسيونس_بيب_386_سوجيست_نورماليزيد_فيرسيون": "okonomiyaki.versions.pep386.suggest_normalized_version",
    "وكونومياكي_فيرسيونس_بيب_386_نورماليزيد_فيرسيون": "okonomiyaki.versions.pep386.NormalizedVersion",
    "وكونومياكي_فيرسيونس_بيب_386_نورماليزيد_فيرسيون_أجزاء_إلى_نص": "okonomiyaki.versions.pep386.NormalizedVersion.parts_to_str",
    "وكونومياكي_فيرسيونس_بيب_386_نورماليزيد_فيرسيون_فروم_أجزاء": "okonomiyaki.versions.pep386.NormalizedVersion.from_parts",
    "وكونومياكي_فيرسيونس_بيب_386_هوج_ماجور_فيرسيون_نوم_خطأ": "okonomiyaki.versions.pep386.HugeMajorVersionNumError",
    "وكونومياكي_فيرسيونس_بيب_386_وركاراوند_PEP_386_وركاراوند_فيرسيون": "okonomiyaki.versions.pep386_workaround.PEP386WorkaroundVersion",
    "وكونومياكي_فيرسيونس_بيب_386_وركاراوند_PEP_386_وركاراوند_فيرسيون_فروم_نص": "okonomiyaki.versions.pep386_workaround.PEP386WorkaroundVersion.from_string",
    "وكونومياكي_فيرسيونس_بيب_386_يراتيونال_فيرسيون_خطأ": "okonomiyaki.versions.pep386.IrrationalVersionError",
    "وكونومياكي_فيرسيونس_بيب_440_PEP_440_فيرسيون": "okonomiyaki.versions.pep440.PEP440Version",
    "وكونومياكي_فيرسيونس_بيب_440_PEP_440_فيرسيون_فروم_نص": "okonomiyaki.versions.pep440.PEP440Version.from_string",
    "وكونومياكي_فيرسيونس_رونتيم_فيرسيون_رونتيم_فيرسيون": "okonomiyaki.versions.runtime_version.RuntimeVersion",
    "وكونومياكي_فيرسيونس_رونتيم_فيرسيون_رونتيم_فيرسيون_فروم_نص": "okonomiyaki.versions.runtime_version.RuntimeVersion.from_string",
    "وكونومياكي_فيرسيونس_سيمفير_سيمانتيك_فيرسيون": "okonomiyaki.versions.semver.SemanticVersion",
    "وكونومياكي_فيرسيونس_سيمفير_سيمانتيك_فيرسيون_فروم_نص": "okonomiyaki.versions.semver.SemanticVersion.from_string",
    "وكونومياكي_فيرسيونس_ميتاداتا_فيرسيون_ميتاداتا_فيرسيون": "okonomiyaki.versions.metadata_version.MetadataVersion",
    "وكونومياكي_فيرسيونس_ميتاداتا_فيرسيون_ميتاداتا_فيرسيون_فروم_نص": "okonomiyaki.versions.metadata_version.MetadataVersion.from_string",
    "وكونومياكي_فيرسيونس_ينبكج_ينبكج_فيرسيون": "okonomiyaki.versions.enpkg.EnpkgVersion",
    "وكونومياكي_فيرسيونس_ينبكج_ينبكج_فيرسيون_فروم_نص": "okonomiyaki.versions.enpkg.EnpkgVersion.from_string",
    "وكونومياكي_فيرسيونس_ينبكج_ينبكج_فيرسيون_فروم_وبستريم_اند_بويلد": "okonomiyaki.versions.enpkg.EnpkgVersion.from_upstream_and_build",
    "وكونومياكي_وتيلس_كومبوت_شا_256": "okonomiyaki.utils.compute_sha256",
    "وكونومياكي_وتيلس_كومبوت_مد_5": "okonomiyaki.utils.compute_md5",
    "وكونومياكي_وتيلس_ميسك_بارس_اسيجنمينتس": "okonomiyaki.utils.misc.parse_assignments",
    "وكونومياكي_وتيلس_ميسك_تيمبدير": "okonomiyaki.utils.misc.tempdir",
    "وكونومياكي_وتيلس_ميسك_ديكود_يف_نيديد": "okonomiyaki.utils.misc.decode_if_needed",
    "وكونومياكي_وتيلس_ميسك_ريكوير_كورلي_تيمبلات": "okonomiyaki.utils.misc.RequireCurlyTemplate",
    "وكونومياكي_وتيلس_ميسك_سوبستيتوت_فاريابل": "okonomiyaki.utils.misc.substitute_variable",
    "وكونومياكي_وتيلس_ميسك_سوبستيتوت_فاريابليس": "okonomiyaki.utils.misc.substitute_variables",
    "وكونومياكي_وتيلس_ميسك_ينكود_يف_نيديد": "okonomiyaki.utils.misc.encode_if_needed",
    "وكونومياكي_يرورس_ميسينج_ميتاداتا": "okonomiyaki.errors.MissingMetadata",
    "وكونومياكي_يرورس_وكونومياكي_خطأ": "okonomiyaki.errors.OkonomiyakiError",
    "وكونومياكي_يرورس_ونسوبورتيد_ميتاداتا": "okonomiyaki.errors.UnsupportedMetadata",
    "وكونومياكي_يرورس_ينفاليد_PEP_440_فيرسيون": "okonomiyaki.errors.InvalidPEP440Version",
    "وكونومياكي_يرورس_ينفاليد_باكاج_فورمات": "okonomiyaki.errors.InvalidPackageFormat",
    "وكونومياكي_يرورس_ينفاليد_ريكويريمينت_نص": "okonomiyaki.errors.InvalidRequirementString",
    "وكونومياكي_يرورس_ينفاليد_ريكويريمينت_نص_هيفين": "okonomiyaki.errors.InvalidRequirementStringHyphen",
    "وكونومياكي_يرورس_ينفاليد_سيمانتيك_فيرسيون": "okonomiyaki.errors.InvalidSemanticVersion",
    "وكونومياكي_يرورس_ينفاليد_فيرسيون": "okonomiyaki.errors.InvalidVersion",
    "وكونومياكي_يرورس_ينفاليد_ميتاداتا": "okonomiyaki.errors.InvalidMetadata",
    "وكونومياكي_يرورس_ينفاليد_ميتاداتا_فيرسيون": "okonomiyaki.errors.InvalidMetadataVersion",
    "وكونومياكي_يرورس_ينفاليد_ميتاداتا_فيلد": "okonomiyaki.errors.InvalidMetadataField",
    "وكونومياكي_يرورس_ينفاليد_يج_اسم": "okonomiyaki.errors.InvalidEggName",
    "وكونومياكي_يرورس_ينفاليد_ينبكج_فيرسيون": "okonomiyaki.errors.InvalidEnpkgVersion",
}

OKONOMIYAKI_CONSTS = {
    "وكونومياكي_وتيلس_تيست_بيانات_DUMMY_رونتيميس_ديريكتوري": "okonomiyaki.utils.test_data.DUMMY_RUNTIMES_DIRECTORY",
    "وكونومياكي_وتيلس_تيست_بيانات_JULIA_افتراضي_0_3_11_RH5_X86_64": "okonomiyaki.utils.test_data.JULIA_DEFAULT_0_3_11_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_JULIA_افتراضي_0_3_11_WIN_X86_64": "okonomiyaki.utils.test_data.JULIA_DEFAULT_0_3_11_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_MKL_10_3_OSX_X86_64": "okonomiyaki.utils.test_data.MKL_10_3_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_MKL_10_3_RH5_X86_64": "okonomiyaki.utils.test_data.MKL_10_3_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_MKL_10_3_RH6_X86_64": "okonomiyaki.utils.test_data.MKL_10_3_RH6_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_MKL_10_3_RH7_X86_64": "okonomiyaki.utils.test_data.MKL_10_3_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_MKL_10_3_WIN_X86_64": "okonomiyaki.utils.test_data.MKL_10_3_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NOSE_1_3_4_OSX_X86_64": "okonomiyaki.utils.test_data.NOSE_1_3_4_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NOSE_1_3_4_RH5_X86_64": "okonomiyaki.utils.test_data.NOSE_1_3_4_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NOSE_1_3_4_RH6_X86_64": "okonomiyaki.utils.test_data.NOSE_1_3_4_RH6_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NOSE_1_3_4_RH7_X86_64": "okonomiyaki.utils.test_data.NOSE_1_3_4_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NOSE_1_3_4_WIN_X86_64": "okonomiyaki.utils.test_data.NOSE_1_3_4_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NUMPY_1_9_2_OSX_X86_64": "okonomiyaki.utils.test_data.NUMPY_1_9_2_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NUMPY_1_9_2_RH5_X86_64": "okonomiyaki.utils.test_data.NUMPY_1_9_2_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NUMPY_1_9_2_RH6_X86_64": "okonomiyaki.utils.test_data.NUMPY_1_9_2_RH6_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NUMPY_1_9_2_RH7_X86_64": "okonomiyaki.utils.test_data.NUMPY_1_9_2_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_NUMPY_1_9_2_WIN_X86_64": "okonomiyaki.utils.test_data.NUMPY_1_9_2_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_R_افتراضي_3_0_0_RH5_X86_64": "okonomiyaki.utils.test_data.R_DEFAULT_3_0_0_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_PYPY_2_6_0_RH5_X86_64": "okonomiyaki.utils.test_data.PYTHON_PYPY_2_6_0_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_10_OSX_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_10_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_10_RH5_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_10_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_10_RH5_X86_64_ينفاليد": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_10_RH5_X86_64_INVALID",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_10_RH6_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_10_RH6_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_10_RH7_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_10_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_10_WIN_X86": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_10_WIN_X86",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_10_WIN_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_10_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_9_OSX_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_9_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_9_RH5_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_9_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_9_RH6_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_9_RH6_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_9_RH7_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_9_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_9_WIN_X86": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_9_WIN_X86",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_2_7_9_WIN_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_2_7_9_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_11_2_OSX_ARM64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_11_2_OSX_ARM64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_11_2_OSX_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_11_2_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_11_2_RH8_ARM64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_11_2_RH8_ARM64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_11_2_RH8_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_11_2_RH8_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_11_2_WIN_ARM64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_11_2_WIN_ARM64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_11_2_WIN_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_11_2_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_4_1_OSX_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_4_1_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_4_1_RH5_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_4_1_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_4_1_RH6_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_4_1_RH6_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_4_1_RH7_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_4_1_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_4_1_WIN_X86": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_4_1_WIN_X86",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_4_1_WIN_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_4_1_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_5_1_OSX_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_5_1_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_5_1_RH5_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_5_1_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_5_1_RH6_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_5_1_RH6_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_5_1_RH7_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_5_1_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_5_1_WIN_X86": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_5_1_WIN_X86",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_5_1_WIN_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_5_1_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_6_5_OSX_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_6_5_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_6_5_RH5_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_6_5_RH5_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_6_5_RH6_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_6_5_RH6_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_6_5_RH7_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_6_5_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_6_5_WIN_X86": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_6_5_WIN_X86",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_6_5_WIN_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_6_5_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_8_8_OSX_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_8_8_OSX_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_8_8_RH7_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_8_8_RH7_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_8_8_WIN_X86": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_8_8_WIN_X86",
    "وكونومياكي_وتيلس_تيست_بيانات_بيثون_كبيثون_3_8_8_WIN_X86_64": "okonomiyaki.utils.test_data.PYTHON_CPYTHON_3_8_8_WIN_X86_64",
    "وكونومياكي_وتيلس_تيست_بيانات_وكونومياكي_0_17_0_PY2": "okonomiyaki.utils.test_data.OKONOMIYAKI_0_17_0_PY2",
    "وكونومياكي_وتيلس_تيست_بيانات_ينفاليد_رونتيم_NO_ميتاداتا_فيرسيون": "okonomiyaki.utils.test_data.INVALID_RUNTIME_NO_METADATA_VERSION",
}

IMPORT_MODULES = ['okonomiyaki', 'okonomiyaki.errors', 'okonomiyaki.platforms.abi', 'okonomiyaki.platforms.epd_platform', 'okonomiyaki.platforms.pep425', 'okonomiyaki.platforms.platform_filters', 'okonomiyaki.platforms.python_implementation', 'okonomiyaki.utils', 'okonomiyaki.utils.misc', 'okonomiyaki.utils.test_data', 'okonomiyaki.versions.enpkg', 'okonomiyaki.versions.metadata_version', 'okonomiyaki.versions.pep386', 'okonomiyaki.versions.pep386_workaround', 'okonomiyaki.versions.pep440', 'okonomiyaki.versions.runtime_version', 'okonomiyaki.versions.semver']
IMPORT_CHECK = r"(?<![\w.])(?:okonomiyaki)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OKONOMIYAKI_HELP = [
    "# okonomiyaki - مكتبة okonomiyaki للغة APL",
]

_OKONOMIYAKI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _okonomiyaki_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OKONOMIYAKI_CONSTS:
        return OKONOMIYAKI_CONSTS[word]
    if word in OKONOMIYAKI_FUNCS:
        return OKONOMIYAKI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OKONOMIYAKI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OKONOMIYAKI_TOKEN.sub(_okonomiyaki_replace, text)
