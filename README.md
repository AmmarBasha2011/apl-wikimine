# مكتبة wikimine للغة APL

مكتبة wikimine للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wikimine`.

## التثبيت

```
عمار مكتبة تحميل wikimine
```

أو من داخل مشروعك:

```apl
استورد wikimine
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wikimine`، فلازم تكون متسطبة:

```
pip install wikimine
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 72، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويكيمين_تاسكس_ونباك_قسّم_ويكيداتا_فرّغ` | `wikimine.tasks.unpack.split_wikidata_dump` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_أدرج_ويكيداتا_باتش` | `wikimine.tasks.wikidata_dump.insert_wikidata_batch` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_أضف_ويكيداتا_فرّغ_فولدير` | `wikimine.tasks.wikidata_dump.add_wikidata_dump_folder` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_بروسيس_ينتيتي` | `wikimine.tasks.wikidata_dump.process_entity` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_بروسيسيد_ينتيتي` | `wikimine.tasks.wikidata_dump.ProcessedEntity` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_تكرار_جسونل` | `wikimine.tasks.wikidata_dump.iter_jsonl` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_جلب_تارجيت_يد` | `wikimine.tasks.wikidata_dump.get_target_id` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_سطّح_باتش` | `wikimine.tasks.wikidata_dump.flatten_batch` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_سمارت_افتح` | `wikimine.tasks.wikidata_dump.smart_open` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_قائمة_ويكيداتا_أجزاء_ملف` | `wikimine.tasks.wikidata_dump.list_wikidata_parts_file` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_يملك_ينجليش_لابيل` | `wikimine.tasks.wikidata_dump.has_english_label` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_يملك_ينجليش_ويكيبيديا_لينك` | `wikimine.tasks.wikidata_dump.has_english_wikipedia_link` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_ينيت_ويكيداتا` | `wikimine.tasks.wikidata_dump.init_wikidata` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فهرس_إنشاء_فهرس` | `wikimine.tasks.wikidata_index.create_index` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فهرس_بويلد_ويكيداتا_فهرس` | `wikimine.tasks.wikidata_index.build_wikidata_index` | دالة |
| `ويكيمين_دب_أساس_موديل` | `wikimine.db.BaseModel` | دالة |
| `ويكيمين_دب_اوتو_كونيكت` | `wikimine.db.auto_connect` | دالة |
| `ويكيمين_دب_كونيكت` | `wikimine.db.connect` | دالة |
| `ويكيمين_دب_ويكيداتا_كليم` | `wikimine.db.WikidataClaim` | دالة |
| `ويكيمين_دب_ويكيداتا_ينتيتي_الياسيس` | `wikimine.db.WikidataEntityAliases` | دالة |
| `ويكيمين_دب_ويكيداتا_ينتيتي_ديسكريبتيونس` | `wikimine.db.WikidataEntityDescriptions` | دالة |
| `ويكيمين_دب_ويكيداتا_ينتيتي_لابيل` | `wikimine.db.WikidataEntityLabel` | دالة |
| `ويكيمين_دب_ويكيداتا_ينتيتي_ين_سيت_لينك` | `wikimine.db.WikidataEntityEnSiteLink` | دالة |
| `ويكيمين_ريلاتيونس_بيوبل` | `wikimine.relations.People` | دالة |
| `ويكيمين_ريلاتيونس_تيبينج_ريلاتيونس` | `wikimine.relations.TypingRelations` | دالة |
| `ويكيمين_ريلاتيونس_لوكاتيون` | `wikimine.relations.Location` | دالة |
| `ويكيمين_ريلاتيونس_وريتين_وركس` | `wikimine.relations.WrittenWorks` | دالة |
| `ويكيمين_كلي_ينسور_هل_فولدير` | `wikimine.cli.ensure_is_folder` | دالة |
| `ويكيمين_كلي_ينسور_هل_ملف` | `wikimine.cli.ensure_is_file` | دالة |
| `ويكيمين_كلي_ينسور_يكسيست` | `wikimine.cli.ensure_exist` | دالة |
| `ويكيمين_كويري_إلى_فار_اسم` | `wikimine.query.to_var_name` | دالة |
| `ويكيمين_كويري_بروبيرتي_مفتاح` | `wikimine.query.PropertyKey` | دالة |
| `ويكيمين_كويري_تري_نتيجة` | `wikimine.query.TreeResult` | دالة |
| `ويكيمين_كويري_تري_نتيجة_إلى_قاموس` | `wikimine.query.TreeResult.to_dict` | دالة |
| `ويكيمين_كويري_تري_نتيجة_سطّح` | `wikimine.query.TreeResult.flatten` | دالة |
| `ويكيمين_كويري_تري_نتيجة_شو` | `wikimine.query.TreeResult.show` | دالة |
| `ويكيمين_كويري_جلب_بروفيل` | `wikimine.query.get_profile` | دالة |
| `ويكيمين_كويري_جلب_تري` | `wikimine.query.get_tree` | دالة |
| `ويكيمين_كويري_جلب_كل_اوت_جوينج_يدجيس` | `wikimine.query.get_all_out_going_edges` | دالة |
| `ويكيمين_كويري_جلب_كلاسيس_من_ينستانك` | `wikimine.query.get_classes_of_instance` | دالة |
| `ويكيمين_كويري_جلب_كومون_كلاسيس` | `wikimine.query.get_common_classes` | دالة |
| `ويكيمين_كويري_جلب_كومون_يدجيس` | `wikimine.query.get_common_edges` | دالة |
| `ويكيمين_كويري_جلب_لابيل` | `wikimine.query.get_label` | دالة |
| `ويكيمين_كويري_قائمة_نيغبورس` | `wikimine.query.list_neighbors` | دالة |
| `ويكيمين_كويري_قائمة_ينستانسيس_من` | `wikimine.query.list_instances_of` | دالة |
| `ويكيمين_كويري_لابيل_عدد` | `wikimine.query.LabelCount` | دالة |
| `ويكيمين_كويري_لابيل_عدد_إلى_قاموس` | `wikimine.query.LabelCount.to_dict` | دالة |
| `ويكيمين_كويري_لابيل_عدد_قائمة` | `wikimine.query.LabelCountList` | دالة |
| `ويكيمين_كويري_لابيل_عدد_قائمة_برينت_سوماري` | `wikimine.query.LabelCountList.print_summary` | دالة |
| `ويكيمين_كويري_لابيل_عدد_قائمة_برينت_كلاس` | `wikimine.query.LabelCountList.print_class` | دالة |
| `ويكيمين_وتيلس_قائمة_ستاتيك_كلاس_ميمبيرس` | `wikimine.utils.list_static_class_members` | دالة |
| `ويكيمين_وتيلس_هل_يمبتي` | `wikimine.utils.is_empty` | دالة |
| `ويكيمين_ويكي_لينك_إنشاء_لينك` | `wikimine.wiki_link.create_link` | دالة |
| `ويكيمين_يكستراكتور_اجريجاتور` | `wikimine.extractor.Aggregator` | دالة |
| `ويكيمين_يكستراكتور_اجريجاتور_أدنى` | `wikimine.extractor.Aggregator.min` | دالة |
| `ويكيمين_يكستراكتور_اجريجاتور_أقصى` | `wikimine.extractor.Aggregator.max` | دالة |
| `ويكيمين_يكستراكتور_اجريجاتور_أول_ور_لاشيء` | `wikimine.extractor.Aggregator.first_or_none` | دالة |
| `ويكيمين_يكستراكتور_اجريجاتور_افتراضي_اج` | `wikimine.extractor.Aggregator.default_agg` | دالة |
| `ويكيمين_يكستراكتور_جاثير` | `wikimine.extractor.gather` | دالة |
| `ويكيمين_يكستراكتور_جاثير_كل` | `wikimine.extractor.gather_all` | دالة |
| `ويكيمين_يكستراكتور_فيتش` | `wikimine.extractor.fetch` | دالة |
| `ويكيمين_يكستراكتور_كليم_يكستراكتور` | `wikimine.extractor.ClaimExtractor` | دالة |
| `ويكيمين_يكستراكتور_كليم_يكستراكتور_جلب_تارجيت_قيمة` | `wikimine.extractor.ClaimExtractor.get_target_value` | دالة |
| `ويكيمين_يكستراكتور_كليم_يكستراكتور_جلب_تارجيت_قيمة_سنة` | `wikimine.extractor.ClaimExtractor.get_target_value_year` | دالة |
| `ويكيمين_يكستراكتور_كليم_يكستراكتور_جلب_تارجيت_لابيل` | `wikimine.extractor.ClaimExtractor.get_target_label` | دالة |
| `ويكيمين_يكستراكتور_كليم_يكستراكتور_جلب_تارجيت_لابيل_اند_يد` | `wikimine.extractor.ClaimExtractor.get_target_label_and_id` | دالة |
| `ويكيمين_ينتيتي_بيوبل` | `wikimine.entity.People` | دالة |
| `ويكيمين_ينتيتي_كومباني` | `wikimine.entity.Company` | دالة |
| `ويكيمين_ينتيتي_كومون_أنواع` | `wikimine.entity.CommonTypes` | دالة |
| `ويكيمين_ينتيتي_لوكاتيون` | `wikimine.entity.Location` | دالة |
| `ويكيمين_ينتيتي_وريتين_ورك` | `wikimine.entity.WrittenWork` | دالة |
| `ويكيمين_ينتيتي_ونيفيرسيتي` | `wikimine.entity.University` | دالة |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_FTS3_ماتشينفو` | `wikimine.tasks.wikidata_dump.FTS3_MATCHINFO` | ثابت |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_FTS4_ماتشينفو` | `wikimine.tasks.wikidata_dump.FTS4_MATCHINFO` | ثابت |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_FTS_فيرسيون` | `wikimine.tasks.wikidata_dump.FTS_VERSION` | ثابت |
| `ويكيمين_تاسكس_ويكيداتا_فرّغ_سيثون_سقليت_يكستينسيونس` | `wikimine.tasks.wikidata_dump.CYTHON_SQLITE_EXTENSIONS` | ثابت |
| `ويكيمين_ينتيتي_كومباني_VW` | `wikimine.entity.Company.VW` | ثابت |
| `ويكيمين_ينتيتي_لوكاتيون_PRC` | `wikimine.entity.Location.PRC` | ثابت |
| `ويكيمين_ينتيتي_لوكاتيون_USA` | `wikimine.entity.Location.USA` | ثابت |
| `ويكيمين_ينتيتي_ونيفيرسيتي_MIT` | `wikimine.entity.University.MIT` | ثابت |
| `ويكيمين_ينتيتي_ونيفيرسيتي_PKU` | `wikimine.entity.University.PKU` | ثابت |
