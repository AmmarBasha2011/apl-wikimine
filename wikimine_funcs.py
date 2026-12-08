"""مولّد تلقائياً — مكتبة wikimine لـ APL.

مكتبة wikimine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wikimine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WIKIMINE_FUNCS = {
    "ويكيمين_تاسكس_ونباك_قسّم_ويكيداتا_فرّغ": "wikimine.tasks.unpack.split_wikidata_dump",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_أدرج_ويكيداتا_باتش": "wikimine.tasks.wikidata_dump.insert_wikidata_batch",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_أضف_ويكيداتا_فرّغ_فولدير": "wikimine.tasks.wikidata_dump.add_wikidata_dump_folder",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_بروسيس_ينتيتي": "wikimine.tasks.wikidata_dump.process_entity",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_بروسيسيد_ينتيتي": "wikimine.tasks.wikidata_dump.ProcessedEntity",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_تكرار_جسونل": "wikimine.tasks.wikidata_dump.iter_jsonl",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_جلب_تارجيت_يد": "wikimine.tasks.wikidata_dump.get_target_id",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_سطّح_باتش": "wikimine.tasks.wikidata_dump.flatten_batch",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_سمارت_افتح": "wikimine.tasks.wikidata_dump.smart_open",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_قائمة_ويكيداتا_أجزاء_ملف": "wikimine.tasks.wikidata_dump.list_wikidata_parts_file",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_يملك_ينجليش_لابيل": "wikimine.tasks.wikidata_dump.has_english_label",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_يملك_ينجليش_ويكيبيديا_لينك": "wikimine.tasks.wikidata_dump.has_english_wikipedia_link",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_ينيت_ويكيداتا": "wikimine.tasks.wikidata_dump.init_wikidata",
    "ويكيمين_تاسكس_ويكيداتا_فهرس_إنشاء_فهرس": "wikimine.tasks.wikidata_index.create_index",
    "ويكيمين_تاسكس_ويكيداتا_فهرس_بويلد_ويكيداتا_فهرس": "wikimine.tasks.wikidata_index.build_wikidata_index",
    "ويكيمين_دب_أساس_موديل": "wikimine.db.BaseModel",
    "ويكيمين_دب_اوتو_كونيكت": "wikimine.db.auto_connect",
    "ويكيمين_دب_كونيكت": "wikimine.db.connect",
    "ويكيمين_دب_ويكيداتا_كليم": "wikimine.db.WikidataClaim",
    "ويكيمين_دب_ويكيداتا_ينتيتي_الياسيس": "wikimine.db.WikidataEntityAliases",
    "ويكيمين_دب_ويكيداتا_ينتيتي_ديسكريبتيونس": "wikimine.db.WikidataEntityDescriptions",
    "ويكيمين_دب_ويكيداتا_ينتيتي_لابيل": "wikimine.db.WikidataEntityLabel",
    "ويكيمين_دب_ويكيداتا_ينتيتي_ين_سيت_لينك": "wikimine.db.WikidataEntityEnSiteLink",
    "ويكيمين_ريلاتيونس_بيوبل": "wikimine.relations.People",
    "ويكيمين_ريلاتيونس_تيبينج_ريلاتيونس": "wikimine.relations.TypingRelations",
    "ويكيمين_ريلاتيونس_لوكاتيون": "wikimine.relations.Location",
    "ويكيمين_ريلاتيونس_وريتين_وركس": "wikimine.relations.WrittenWorks",
    "ويكيمين_كلي_ينسور_هل_فولدير": "wikimine.cli.ensure_is_folder",
    "ويكيمين_كلي_ينسور_هل_ملف": "wikimine.cli.ensure_is_file",
    "ويكيمين_كلي_ينسور_يكسيست": "wikimine.cli.ensure_exist",
    "ويكيمين_كويري_إلى_فار_اسم": "wikimine.query.to_var_name",
    "ويكيمين_كويري_بروبيرتي_مفتاح": "wikimine.query.PropertyKey",
    "ويكيمين_كويري_تري_نتيجة": "wikimine.query.TreeResult",
    "ويكيمين_كويري_تري_نتيجة_إلى_قاموس": "wikimine.query.TreeResult.to_dict",
    "ويكيمين_كويري_تري_نتيجة_سطّح": "wikimine.query.TreeResult.flatten",
    "ويكيمين_كويري_تري_نتيجة_شو": "wikimine.query.TreeResult.show",
    "ويكيمين_كويري_جلب_بروفيل": "wikimine.query.get_profile",
    "ويكيمين_كويري_جلب_تري": "wikimine.query.get_tree",
    "ويكيمين_كويري_جلب_كل_اوت_جوينج_يدجيس": "wikimine.query.get_all_out_going_edges",
    "ويكيمين_كويري_جلب_كلاسيس_من_ينستانك": "wikimine.query.get_classes_of_instance",
    "ويكيمين_كويري_جلب_كومون_كلاسيس": "wikimine.query.get_common_classes",
    "ويكيمين_كويري_جلب_كومون_يدجيس": "wikimine.query.get_common_edges",
    "ويكيمين_كويري_جلب_لابيل": "wikimine.query.get_label",
    "ويكيمين_كويري_قائمة_نيغبورس": "wikimine.query.list_neighbors",
    "ويكيمين_كويري_قائمة_ينستانسيس_من": "wikimine.query.list_instances_of",
    "ويكيمين_كويري_لابيل_عدد": "wikimine.query.LabelCount",
    "ويكيمين_كويري_لابيل_عدد_إلى_قاموس": "wikimine.query.LabelCount.to_dict",
    "ويكيمين_كويري_لابيل_عدد_قائمة": "wikimine.query.LabelCountList",
    "ويكيمين_كويري_لابيل_عدد_قائمة_برينت_سوماري": "wikimine.query.LabelCountList.print_summary",
    "ويكيمين_كويري_لابيل_عدد_قائمة_برينت_كلاس": "wikimine.query.LabelCountList.print_class",
    "ويكيمين_وتيلس_قائمة_ستاتيك_كلاس_ميمبيرس": "wikimine.utils.list_static_class_members",
    "ويكيمين_وتيلس_هل_يمبتي": "wikimine.utils.is_empty",
    "ويكيمين_ويكي_لينك_إنشاء_لينك": "wikimine.wiki_link.create_link",
    "ويكيمين_يكستراكتور_اجريجاتور": "wikimine.extractor.Aggregator",
    "ويكيمين_يكستراكتور_اجريجاتور_أدنى": "wikimine.extractor.Aggregator.min",
    "ويكيمين_يكستراكتور_اجريجاتور_أقصى": "wikimine.extractor.Aggregator.max",
    "ويكيمين_يكستراكتور_اجريجاتور_أول_ور_لاشيء": "wikimine.extractor.Aggregator.first_or_none",
    "ويكيمين_يكستراكتور_اجريجاتور_افتراضي_اج": "wikimine.extractor.Aggregator.default_agg",
    "ويكيمين_يكستراكتور_جاثير": "wikimine.extractor.gather",
    "ويكيمين_يكستراكتور_جاثير_كل": "wikimine.extractor.gather_all",
    "ويكيمين_يكستراكتور_فيتش": "wikimine.extractor.fetch",
    "ويكيمين_يكستراكتور_كليم_يكستراكتور": "wikimine.extractor.ClaimExtractor",
    "ويكيمين_يكستراكتور_كليم_يكستراكتور_جلب_تارجيت_قيمة": "wikimine.extractor.ClaimExtractor.get_target_value",
    "ويكيمين_يكستراكتور_كليم_يكستراكتور_جلب_تارجيت_قيمة_سنة": "wikimine.extractor.ClaimExtractor.get_target_value_year",
    "ويكيمين_يكستراكتور_كليم_يكستراكتور_جلب_تارجيت_لابيل": "wikimine.extractor.ClaimExtractor.get_target_label",
    "ويكيمين_يكستراكتور_كليم_يكستراكتور_جلب_تارجيت_لابيل_اند_يد": "wikimine.extractor.ClaimExtractor.get_target_label_and_id",
    "ويكيمين_ينتيتي_بيوبل": "wikimine.entity.People",
    "ويكيمين_ينتيتي_كومباني": "wikimine.entity.Company",
    "ويكيمين_ينتيتي_كومون_أنواع": "wikimine.entity.CommonTypes",
    "ويكيمين_ينتيتي_لوكاتيون": "wikimine.entity.Location",
    "ويكيمين_ينتيتي_وريتين_ورك": "wikimine.entity.WrittenWork",
    "ويكيمين_ينتيتي_ونيفيرسيتي": "wikimine.entity.University",
}

WIKIMINE_CONSTS = {
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_FTS3_ماتشينفو": "wikimine.tasks.wikidata_dump.FTS3_MATCHINFO",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_FTS4_ماتشينفو": "wikimine.tasks.wikidata_dump.FTS4_MATCHINFO",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_FTS_فيرسيون": "wikimine.tasks.wikidata_dump.FTS_VERSION",
    "ويكيمين_تاسكس_ويكيداتا_فرّغ_سيثون_سقليت_يكستينسيونس": "wikimine.tasks.wikidata_dump.CYTHON_SQLITE_EXTENSIONS",
    "ويكيمين_ينتيتي_كومباني_VW": "wikimine.entity.Company.VW",
    "ويكيمين_ينتيتي_لوكاتيون_PRC": "wikimine.entity.Location.PRC",
    "ويكيمين_ينتيتي_لوكاتيون_USA": "wikimine.entity.Location.USA",
    "ويكيمين_ينتيتي_ونيفيرسيتي_MIT": "wikimine.entity.University.MIT",
    "ويكيمين_ينتيتي_ونيفيرسيتي_PKU": "wikimine.entity.University.PKU",
}

IMPORT_MODULES = ['wikimine', 'wikimine.cli', 'wikimine.db', 'wikimine.entity', 'wikimine.extractor', 'wikimine.query', 'wikimine.relations', 'wikimine.tasks.unpack', 'wikimine.tasks.wikidata_dump', 'wikimine.tasks.wikidata_index', 'wikimine.utils', 'wikimine.wiki_link']
IMPORT_CHECK = r"(?<![\w.])(?:wikimine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WIKIMINE_HELP = [
    "# wikimine - مكتبة wikimine للغة APL",
]

_WIKIMINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wikimine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WIKIMINE_CONSTS:
        return WIKIMINE_CONSTS[word]
    if word in WIKIMINE_FUNCS:
        return WIKIMINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WIKIMINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WIKIMINE_TOKEN.sub(_wikimine_replace, text)
