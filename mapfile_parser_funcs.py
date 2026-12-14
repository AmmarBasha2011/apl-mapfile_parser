"""مولّد تلقائياً — مكتبة mapfile_parser لـ APL.

مكتبة mapfile_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mapfile_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAPFILE_PARSER_FUNCS = {
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات": "mapfile_parser.progress_stats.ProgressStats",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_اس_جسون_ينتري": "mapfile_parser.progress_stats.ProgressStats.asJsonEntry",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_برينت": "mapfile_parser.progress_stats.ProgressStats.print",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_برينت_هيدير": "mapfile_parser.progress_stats.ProgressStats.printHeader",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_جلب_اس_فروجريس_ينتري": "mapfile_parser.progress_stats.ProgressStats.getAsFrogressEntry",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_جلب_هيدير_اس_نص": "mapfile_parser.progress_stats.ProgressStats.getHeaderAsStr",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_جلب_ينتري_اس_نص": "mapfile_parser.progress_stats.ProgressStats.getEntryAsStr",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_ديكومبيد_بيرسينتاج": "mapfile_parser.progress_stats.ProgressStats.decompedPercentage",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_ديكومبيد_بيرسينتاج_إجمالي": "mapfile_parser.progress_stats.ProgressStats.decompedPercentageTotal",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_ونديكومبيد_بيرسينتاج": "mapfile_parser.progress_stats.ProgressStats.undecompedPercentage",
    "مابفيل_بارسير_بروجريس_إحصاءات_بروجريس_إحصاءات_ونديكومبيد_بيرسينتاج_إجمالي": "mapfile_parser.progress_stats.ProgressStats.undecompedPercentageTotal",
    "مابفيل_بارسير_بروجريس_إحصاءات_برينت_إحصاءات": "mapfile_parser.progress_stats.printStats",
    "مابفيل_بارسير_بروجريس_إحصاءات_رس_برينت_إحصاءات": "mapfile_parser.progress_stats_rs.printStats",
    "مابفيل_بارسير_ريبورت_كاتيجوريس": "mapfile_parser.ReportCategories",
    "مابفيل_بارسير_ريبورت_كاتيجوريس_بوش": "mapfile_parser.ReportCategories.push",
    "مابفيل_بارسير_ريبورت_كاتيجوريس_ضبط_ريبورت_بيانات": "mapfile_parser.ReportCategories.setReportData",
    "مابفيل_بارسير_فرونتيندس_أول_ديف_أضف_سوبارسير": "mapfile_parser.frontends.first_diff.addSubparser",
    "مابفيل_بارسير_فرونتيندس_أول_ديف_بروسيس_ارجومينتس": "mapfile_parser.frontends.first_diff.processArguments",
    "مابفيل_بارسير_فرونتيندس_أول_ديف_دو_أول_ديف": "mapfile_parser.frontends.first_diff.doFirstDiff",
    "مابفيل_بارسير_فرونتيندس_بج_64_سيمس_أضف_سوبارسير": "mapfile_parser.frontends.pj64_syms.addSubparser",
    "مابفيل_بارسير_فرونتيندس_بج_64_سيمس_اكتب_بج_64_سيمس_إلى_ملف": "mapfile_parser.frontends.pj64_syms.writePj64SymsToFile",
    "مابفيل_بارسير_فرونتيندس_بج_64_سيمس_بروسيس_ارجومينتس": "mapfile_parser.frontends.pj64_syms.processArguments",
    "مابفيل_بارسير_فرونتيندس_بج_64_سيمس_دو_بج_64_سيمس": "mapfile_parser.frontends.pj64_syms.doPj64Syms",
    "مابفيل_بارسير_فرونتيندس_بروجريس_أضف_سوبارسير": "mapfile_parser.frontends.progress.addSubparser",
    "مابفيل_بارسير_فرونتيندس_بروجريس_بروسيس_ارجومينتس": "mapfile_parser.frontends.progress.processArguments",
    "مابفيل_بارسير_فرونتيندس_بروجريس_جلب_بروجريس": "mapfile_parser.frontends.progress.getProgress",
    "مابفيل_بارسير_فرونتيندس_بروجريس_دو_بروجريس": "mapfile_parser.frontends.progress.doProgress",
    "مابفيل_بارسير_فرونتيندس_بس_تشيك_أضف_سوبارسير": "mapfile_parser.frontends.bss_check.addSubparser",
    "مابفيل_بارسير_فرونتيندس_بس_تشيك_بروسيس_ارجومينتس": "mapfile_parser.frontends.bss_check.processArguments",
    "مابفيل_بارسير_فرونتيندس_بس_تشيك_برينت_سيمبول_كومباريسون": "mapfile_parser.frontends.bss_check.printSymbolComparison",
    "مابفيل_بارسير_فرونتيندس_بس_تشيك_برينت_سيمبول_كومباريسون_اس_كسف": "mapfile_parser.frontends.bss_check.printSymbolComparisonAsCsv",
    "مابفيل_بارسير_فرونتيندس_بس_تشيك_برينت_سيمبول_كومباريسون_اس_ليستينج": "mapfile_parser.frontends.bss_check.printSymbolComparisonAsListing",
    "مابفيل_بارسير_فرونتيندس_بس_تشيك_برينت_ملف_كومباريسون": "mapfile_parser.frontends.bss_check.printFileComparison",
    "مابفيل_بارسير_فرونتيندس_بس_تشيك_جلب_كومباريسون": "mapfile_parser.frontends.bss_check.getComparison",
    "مابفيل_بارسير_فرونتيندس_بس_تشيك_دو_بس_تشيك": "mapfile_parser.frontends.bss_check.doBssCheck",
    "مابفيل_بارسير_فرونتيندس_جسونيفي_أضف_سوبارسير": "mapfile_parser.frontends.jsonify.addSubparser",
    "مابفيل_بارسير_فرونتيندس_جسونيفي_بروسيس_ارجومينتس": "mapfile_parser.frontends.jsonify.processArguments",
    "مابفيل_بارسير_فرونتيندس_جسونيفي_دو_جسونيفي": "mapfile_parser.frontends.jsonify.doJsonify",
    "مابفيل_بارسير_فرونتيندس_سيم_معلومات_أضف_سوبارسير": "mapfile_parser.frontends.sym_info.addSubparser",
    "مابفيل_بارسير_فرونتيندس_سيم_معلومات_بروسيس_ارجومينتس": "mapfile_parser.frontends.sym_info.processArguments",
    "مابفيل_بارسير_فرونتيندس_سيم_معلومات_دو_سيم_معلومات": "mapfile_parser.frontends.sym_info.doSymInfo",
    "مابفيل_بارسير_فرونتيندس_سيم_معلومات_كرر_سيمبولس": "mapfile_parser.frontends.sym_info.iterateSymbols",
    "مابفيل_بارسير_فرونتيندس_سيمبول_سيزيس_كسف_أضف_سوبارسير": "mapfile_parser.frontends.symbol_sizes_csv.addSubparser",
    "مابفيل_بارسير_فرونتيندس_سيمبول_سيزيس_كسف_بروسيس_ارجومينتس": "mapfile_parser.frontends.symbol_sizes_csv.processArguments",
    "مابفيل_بارسير_فرونتيندس_سيمبول_سيزيس_كسف_دو_سيمبول_سيزيس_كسف": "mapfile_parser.frontends.symbol_sizes_csv.doSymbolSizesCsv",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_أضف_سوبارسير": "mapfile_parser.frontends.objdiff_report.addSubparser",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_بروسيس_ارجومينتس": "mapfile_parser.frontends.objdiff_report.processArguments",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_برينت_افتراضي_كاتيجوريس": "mapfile_parser.frontends.objdiff_report.printDefaultCategories",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_دو_وبجديف_ريبورت": "mapfile_parser.frontends.objdiff_report.doObjdiffReport",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_سبيسيفيك_سيتينجس": "mapfile_parser.frontends.objdiff_report.SpecificSettings",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_سبيسيفيك_سيتينجس_فروم_ديكومب_إعداد": "mapfile_parser.frontends.objdiff_report.SpecificSettings.fromDecompConfig",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_سوماري_تابل_إعداد": "mapfile_parser.frontends.objdiff_report.SummaryTableConfig",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_كاتيجوري": "mapfile_parser.frontends.objdiff_report.Category",
    "مابفيل_بارسير_فرونتيندس_وبجديف_ريبورت_كاتيجوري_فروم_قاموس": "mapfile_parser.frontends.objdiff_report.Category.from_dict",
    "مابفيل_بارسير_فرونتيندس_وبلود_فروجريس_أضف_سوبارسير": "mapfile_parser.frontends.upload_frogress.addSubparser",
    "مابفيل_بارسير_فرونتيندس_وبلود_فروجريس_بروسيس_ارجومينتس": "mapfile_parser.frontends.upload_frogress.processArguments",
    "مابفيل_بارسير_فرونتيندس_وبلود_فروجريس_جلب_فروجريس_ينتريس_فروم_إحصاءات": "mapfile_parser.frontends.upload_frogress.getFrogressEntriesFromStats",
    "مابفيل_بارسير_فرونتيندس_وبلود_فروجريس_دو_وبلود_فروجريس": "mapfile_parser.frontends.upload_frogress.doUploadFrogress",
    "مابفيل_بارسير_فرونتيندس_وبلود_فروجريس_وبلود_ينتريس_إلى_فروجريس": "mapfile_parser.frontends.upload_frogress.uploadEntriesToFrogress",
    "مابفيل_بارسير_مابفيل_سيجمينت": "mapfile_parser.mapfile.Segment",
    "مابفيل_بارسير_مابفيل_سيجمينت_ألحق_سيكتيون": "mapfile_parser.mapfile.Segment.appendSection",
    "مابفيل_بارسير_مابفيل_سيجمينت_ألحق_ملف": "mapfile_parser.mapfile.Segment.appendFile",
    "مابفيل_بارسير_مابفيل_سيجمينت_إلى_جسون": "mapfile_parser.mapfile.Segment.toJson",
    "مابفيل_بارسير_مابفيل_سيجمينت_إلى_كسف": "mapfile_parser.mapfile.Segment.toCsv",
    "مابفيل_بارسير_مابفيل_سيجمينت_إلى_كسف_سيمبولس": "mapfile_parser.mapfile.Segment.toCsvSymbols",
    "مابفيل_بارسير_مابفيل_سيجمينت_انسخ_سيكتيون_قائمة": "mapfile_parser.mapfile.Segment.copySectionList",
    "مابفيل_بارسير_مابفيل_سيجمينت_انسخ_ملف_قائمة": "mapfile_parser.mapfile.Segment.copyFileList",
    "مابفيل_بارسير_مابفيل_سيجمينت_برينت_اس_كسف": "mapfile_parser.mapfile.Segment.printAsCsv",
    "مابفيل_بارسير_مابفيل_سيجمينت_برينت_سيمبولس_كسف": "mapfile_parser.mapfile.Segment.printSymbolsCsv",
    "مابفيل_بارسير_مابفيل_سيجمينت_جد_بوسيبل_سيمبول_حسب_فرام": "mapfile_parser.mapfile.Segment.findPossibleSymbolByVram",
    "مابفيل_بارسير_مابفيل_سيجمينت_جد_بوسيبل_سيمبول_حسب_فروم": "mapfile_parser.mapfile.Segment.findPossibleSymbolByVrom",
    "مابفيل_بارسير_مابفيل_سيجمينت_جد_بوسيبل_سيمبولس_حسب_اسم": "mapfile_parser.mapfile.Segment.findPossibleSymbolsByName",
    "مابفيل_بارسير_مابفيل_سيجمينت_جد_سيمبول_حسب_اسم": "mapfile_parser.mapfile.Segment.findSymbolByName",
    "مابفيل_بارسير_مابفيل_سيجمينت_جد_سيمبول_حسب_فرام": "mapfile_parser.mapfile.Segment.findSymbolByVram",
    "مابفيل_بارسير_مابفيل_سيجمينت_جد_سيمبول_حسب_فرام_ور_فروم": "mapfile_parser.mapfile.Segment.findSymbolByVramOrVrom",
    "مابفيل_بارسير_مابفيل_سيجمينت_جد_سيمبول_حسب_فروم": "mapfile_parser.mapfile.Segment.findSymbolByVrom",
    "مابفيل_بارسير_مابفيل_سيجمينت_جلب_يفيري_سيكتيون_يكسيبت_سيكتيون_نوع": "mapfile_parser.mapfile.Segment.getEverySectionExceptSectionType",
    "مابفيل_بارسير_مابفيل_سيجمينت_جلب_يفيري_ملف_يكسيبت_سيكتيون_نوع": "mapfile_parser.mapfile.Segment.getEveryFileExceptSectionType",
    "مابفيل_بارسير_مابفيل_سيجمينت_سيرياليز_حجم": "mapfile_parser.mapfile.Segment.serializeSize",
    "مابفيل_بارسير_مابفيل_سيجمينت_سيرياليز_فرام": "mapfile_parser.mapfile.Segment.serializeVram",
    "مابفيل_بارسير_مابفيل_سيجمينت_سيرياليز_فروم": "mapfile_parser.mapfile.Segment.serializeVrom",
    "مابفيل_بارسير_مابفيل_سيجمينت_صفّي_حسب_سيكتيون_نوع": "mapfile_parser.mapfile.Segment.filterBySectionType",
    "مابفيل_بارسير_مابفيل_سيجمينت_ضبط_سيكتيون_قائمة": "mapfile_parser.mapfile.Segment.setSectionList",
    "مابفيل_بارسير_مابفيل_سيجمينت_ضبط_ملف_قائمة": "mapfile_parser.mapfile.Segment.setFileList",
    "مابفيل_بارسير_مابفيل_سيجمينت_كلون": "mapfile_parser.mapfile.Segment.clone",
    "مابفيل_بارسير_مابفيل_سيجمينت_كلون_نو_سيكتيونليست": "mapfile_parser.mapfile.Segment.cloneNoSectionlist",
    "مابفيل_بارسير_مابفيل_سيجمينت_ميكس_فولديرس": "mapfile_parser.mapfile.Segment.mixFolders",
    "مابفيل_بارسير_مابفيل_سيجمينت_يحتوي_فرام": "mapfile_parser.mapfile.Segment.containsVram",
    "مابفيل_بارسير_مابفيل_سيجمينت_يحتوي_فروم": "mapfile_parser.mapfile.Segment.containsVrom",
    "مابفيل_بارسير_مابفيل_سيكتيون": "mapfile_parser.mapfile.Section",
    "مابفيل_بارسير_مابفيل_سيكتيون_ألحق_سيمبول": "mapfile_parser.mapfile.Section.appendSymbol",
    "مابفيل_بارسير_مابفيل_سيكتيون_إلى_جسون": "mapfile_parser.mapfile.Section.toJson",
    "مابفيل_بارسير_مابفيل_سيكتيون_إلى_كسف": "mapfile_parser.mapfile.Section.toCsv",
    "مابفيل_بارسير_مابفيل_سيكتيون_إلى_كسف_هيدير": "mapfile_parser.mapfile.Section.toCsvHeader",
    "مابفيل_بارسير_مابفيل_سيكتيون_اس_نص": "mapfile_parser.mapfile.Section.asStr",
    "مابفيل_بارسير_مابفيل_سيكتيون_انسخ_سيمبول_قائمة": "mapfile_parser.mapfile.Section.copySymbolList",
    "مابفيل_بارسير_مابفيل_سيكتيون_برينت_اس_كسف": "mapfile_parser.mapfile.Section.printAsCsv",
    "مابفيل_بارسير_مابفيل_سيكتيون_برينت_كسف_هيدير": "mapfile_parser.mapfile.Section.printCsvHeader",
    "مابفيل_بارسير_مابفيل_سيكتيون_جد_سيمبول_حسب_اسم": "mapfile_parser.mapfile.Section.findSymbolByName",
    "مابفيل_بارسير_مابفيل_سيكتيون_جد_سيمبول_حسب_فرام": "mapfile_parser.mapfile.Section.findSymbolByVram",
    "مابفيل_بارسير_مابفيل_سيكتيون_جد_سيمبول_حسب_فرام_ور_فروم": "mapfile_parser.mapfile.Section.findSymbolByVramOrVrom",
    "مابفيل_بارسير_مابفيل_سيكتيون_جد_سيمبول_حسب_فروم": "mapfile_parser.mapfile.Section.findSymbolByVrom",
    "مابفيل_بارسير_مابفيل_سيكتيون_جلب_اسم": "mapfile_parser.mapfile.Section.getName",
    "مابفيل_بارسير_مابفيل_سيكتيون_سيرياليز_حجم": "mapfile_parser.mapfile.Section.serializeSize",
    "مابفيل_بارسير_مابفيل_سيكتيون_سيرياليز_فرام": "mapfile_parser.mapfile.Section.serializeVram",
    "مابفيل_بارسير_مابفيل_سيكتيون_سيرياليز_فروم": "mapfile_parser.mapfile.Section.serializeVrom",
    "مابفيل_بارسير_مابفيل_سيكتيون_ضبط_سيمبول_قائمة": "mapfile_parser.mapfile.Section.setSymbolList",
    "مابفيل_بارسير_مابفيل_سيكتيون_كلون": "mapfile_parser.mapfile.Section.clone",
    "مابفيل_بارسير_مابفيل_سيكتيون_يحتوي_فرام": "mapfile_parser.mapfile.Section.containsVram",
    "مابفيل_بارسير_مابفيل_سيكتيون_يحتوي_فروم": "mapfile_parser.mapfile.Section.containsVrom",
    "مابفيل_بارسير_مابفيل_سيمبول": "mapfile_parser.mapfile.Symbol",
    "مابفيل_بارسير_مابفيل_سيمبول_إلى_جسون": "mapfile_parser.mapfile.Symbol.toJson",
    "مابفيل_بارسير_مابفيل_سيمبول_إلى_كسف": "mapfile_parser.mapfile.Symbol.toCsv",
    "مابفيل_بارسير_مابفيل_سيمبول_إلى_كسف_هيدير": "mapfile_parser.mapfile.Symbol.toCsvHeader",
    "مابفيل_بارسير_مابفيل_سيمبول_برينت_اس_كسف": "mapfile_parser.mapfile.Symbol.printAsCsv",
    "مابفيل_بارسير_مابفيل_سيمبول_برينت_كسف_هيدير": "mapfile_parser.mapfile.Symbol.printCsvHeader",
    "مابفيل_بارسير_مابفيل_سيمبول_جلب_حجم_نص": "mapfile_parser.mapfile.Symbol.getSizeStr",
    "مابفيل_بارسير_مابفيل_سيمبول_جلب_فرام_نص": "mapfile_parser.mapfile.Symbol.getVramStr",
    "مابفيل_بارسير_مابفيل_سيمبول_جلب_فروم_نص": "mapfile_parser.mapfile.Symbol.getVromStr",
    "مابفيل_بارسير_مابفيل_سيمبول_سيرياليز_حجم": "mapfile_parser.mapfile.Symbol.serializeSize",
    "مابفيل_بارسير_مابفيل_سيمبول_سيرياليز_فرام": "mapfile_parser.mapfile.Symbol.serializeVram",
    "مابفيل_بارسير_مابفيل_سيمبول_سيرياليز_فروم": "mapfile_parser.mapfile.Symbol.serializeVrom",
    "مابفيل_بارسير_مابفيل_سيمبول_كلون": "mapfile_parser.mapfile.Symbol.clone",
    "مابفيل_بارسير_مابفيل_سيمبول_كومباريسون_معلومات": "mapfile_parser.mapfile.SymbolComparisonInfo",
    "مابفيل_بارسير_مابفيل_طبّق_ملف": "mapfile_parser.mapfile.MapFile",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_ألحق_سيجمينت": "mapfile_parser.mapfile.MapFile.appendSegment",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_إلى_جسون": "mapfile_parser.mapfile.MapFile.toJson",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_إلى_كسف": "mapfile_parser.mapfile.MapFile.toCsv",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_إلى_كسف_سيمبولس": "mapfile_parser.mapfile.MapFile.toCsvSymbols",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_اقرأ_طبّق_ملف": "mapfile_parser.mapfile.MapFile.readMapFile",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_اكتب_وبجديف_ريبورت_إلى_ملف": "mapfile_parser.mapfile.MapFile.writeObjdiffReportToFile",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_انسخ_سيجمينت_قائمة": "mapfile_parser.mapfile.MapFile.copySegmentList",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_بارس_طبّق_كونتينتس": "mapfile_parser.mapfile.MapFile.parseMapContents",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_بارس_طبّق_كونتينتس_GNU": "mapfile_parser.mapfile.MapFile.parseMapContentsGNU",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_بارس_طبّق_كونتينتس_LLD": "mapfile_parser.mapfile.MapFile.parseMapContentsLLD",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_برينت_اس_كسف": "mapfile_parser.mapfile.MapFile.printAsCsv",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_برينت_سيمبولس_كسف": "mapfile_parser.mapfile.MapFile.printSymbolsCsv",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جد_بوسيبل_سيمبولس_حسب_اسم": "mapfile_parser.mapfile.MapFile.findPossibleSymbolsByName",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جد_بوسيبل_سيمبولس_حسب_فرام": "mapfile_parser.mapfile.MapFile.findPossibleSymbolsByVram",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جد_بوسيبل_سيمبولس_حسب_فروم": "mapfile_parser.mapfile.MapFile.findPossibleSymbolsByVrom",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جد_سيمبول_حسب_اسم": "mapfile_parser.mapfile.MapFile.findSymbolByName",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جد_سيمبول_حسب_فرام": "mapfile_parser.mapfile.MapFile.findSymbolByVram",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جد_سيمبول_حسب_فرام_ور_فروم": "mapfile_parser.mapfile.MapFile.findSymbolByVramOrVrom",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جد_سيمبول_حسب_فروم": "mapfile_parser.mapfile.MapFile.findSymbolByVrom",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جد_لويست_ديفيرينج_سيمبول": "mapfile_parser.mapfile.MapFile.findLowestDifferingSymbol",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جديد_فروم_جنو_طبّق_نص": "mapfile_parser.mapfile.MapFile.newFromGnuMapStr",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جديد_فروم_طبّق_ملف": "mapfile_parser.mapfile.MapFile.newFromMapFile",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جديد_فروم_طبّق_نص": "mapfile_parser.mapfile.MapFile.newFromMapStr",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جديد_فروم_لد_طبّق_نص": "mapfile_parser.mapfile.MapFile.newFromLldMapStr",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جديد_فروم_مو_طبّق_نص": "mapfile_parser.mapfile.MapFile.newFromMwMapStr",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جلب_بروجريس": "mapfile_parser.mapfile.MapFile.getProgress",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_جلب_يفيري_ملف_يكسيبت_سيكتيون_نوع": "mapfile_parser.mapfile.MapFile.getEveryFileExceptSectionType",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_ريسولف_بارتيالي_لينكيد_فيليس": "mapfile_parser.mapfile.MapFile.resolvePartiallyLinkedFiles",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_صفّي_حسب_سيكتيون_نوع": "mapfile_parser.mapfile.MapFile.filterBySectionType",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_ضبط_سيجمينت_قائمة": "mapfile_parser.mapfile.MapFile.setSegmentList",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_فيكسوب_نون_ماتشينج_سيمبولس": "mapfile_parser.mapfile.MapFile.fixupNonMatchingSymbols",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_كلون": "mapfile_parser.mapfile.MapFile.clone",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_كومبار_فيليس_اند_سيمبولس": "mapfile_parser.mapfile.MapFile.compareFilesAndSymbols",
    "مابفيل_بارسير_مابفيل_طبّق_ملف_ميكس_فولديرس": "mapfile_parser.mapfile.MapFile.mixFolders",
    "مابفيل_بارسير_مابفيل_فاوند_سيمبول_معلومات": "mapfile_parser.mapfile.FoundSymbolInfo",
    "مابفيل_بارسير_مابفيل_فاوند_سيمبول_معلومات_جلب_اس_نص": "mapfile_parser.mapfile.FoundSymbolInfo.getAsStr",
    "مابفيل_بارسير_مابفيل_فاوند_سيمبول_معلومات_جلب_اس_نص_زائد_وفسيت": "mapfile_parser.mapfile.FoundSymbolInfo.getAsStrPlusOffset",
    "مابفيل_بارسير_مابفيل_مابس_كومباريسون_معلومات": "mapfile_parser.mapfile.MapsComparisonInfo",
    "مابفيل_بارسير_مابفيل_ميب_فاوند_سيمبول_معلومات": "mapfile_parser.mapfile.MaybeFoundSymbolInfo",
    "مابفيل_بارسير_مابفيل_ميب_فاوند_سيمبول_معلومات_جلب_اس_نص_زائد_وفسيت": "mapfile_parser.mapfile.MaybeFoundSymbolInfo.getAsStrPlusOffset",
    "مابفيل_بارسير_وتيلس_اقرأ_ملف_اس_بيتيري": "mapfile_parser.utils.readFileAsBytearray",
    "مابفيل_بارسير_وتيلس_جلب_جيت_كوميت_تيميستامب": "mapfile_parser.utils.getGitCommitTimestamp",
    "مابفيل_بارسير_وتيلس_جلب_جيت_كوميت_هاش": "mapfile_parser.utils.getGitCommitHash",
    "مابفيل_بارسير_وتيلس_جلب_فروجريس_بيانات_قاموس": "mapfile_parser.utils.getFrogressDataDict",
    "مابفيل_بارسير_وتيلس_جلب_فروجريس_كاتيجوريس_قاموس": "mapfile_parser.utils.getFrogressCategoriesDict",
    "مابفيل_بارسير_وتيلس_جينيرات_فروجريس_يندبوينت_ورل": "mapfile_parser.utils.generateFrogressEndpointUrl",
    "مابفيل_بارسير_وتيلس_كونفيرتيبل_إلى_صحيح": "mapfile_parser.utils.convertibleToInt",
    "مابفيل_بارسير_وتيلس_هيكسبيتيس": "mapfile_parser.utils.hexbytes",
    "مابفيل_بارسير_وتيلس_يبرينت": "mapfile_parser.utils.eprint",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت": "mapfile_parser.internals.objdiff_report.Report",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_اس_تابل_نص": "mapfile_parser.internals.objdiff_report.Report.asTableStr",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_اقرأ_ملف": "mapfile_parser.internals.objdiff_report.Report.readFile",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_فروم_قاموس": "mapfile_parser.internals.objdiff_report.Report.fromDict",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_كاتيجوري": "mapfile_parser.internals.objdiff_report.ReportCategory",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_كاتيجوري_فروم_قاموس": "mapfile_parser.internals.objdiff_report.ReportCategory.fromDict",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_ميسوريس": "mapfile_parser.internals.objdiff_report.ReportMeasures",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_ميسوريس_اس_ينتري_نص": "mapfile_parser.internals.objdiff_report.ReportMeasures.as_entry_str",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_ميسوريس_فروم_قاموس": "mapfile_parser.internals.objdiff_report.ReportMeasures.fromDict",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_ونيت": "mapfile_parser.internals.objdiff_report.ReportUnit",
    "مابفيل_بارسير_ينتيرنالس_وبجديف_ريبورت_ريبورت_ونيت_فروم_قاموس": "mapfile_parser.internals.objdiff_report.ReportUnit.fromDict",
}

MAPFILE_PARSER_CONSTS = {
}

IMPORT_MODULES = ['mapfile_parser', 'mapfile_parser.frontends.bss_check', 'mapfile_parser.frontends.first_diff', 'mapfile_parser.frontends.jsonify', 'mapfile_parser.frontends.objdiff_report', 'mapfile_parser.frontends.pj64_syms', 'mapfile_parser.frontends.progress', 'mapfile_parser.frontends.sym_info', 'mapfile_parser.frontends.symbol_sizes_csv', 'mapfile_parser.frontends.upload_frogress', 'mapfile_parser.internals.objdiff_report', 'mapfile_parser.mapfile', 'mapfile_parser.progress_stats', 'mapfile_parser.progress_stats_rs', 'mapfile_parser.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mapfile_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAPFILE_PARSER_HELP = [
    "# mapfile_parser - مكتبة mapfile_parser للغة APL",
]

_MAPFILE_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mapfile_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAPFILE_PARSER_CONSTS:
        return MAPFILE_PARSER_CONSTS[word]
    if word in MAPFILE_PARSER_FUNCS:
        return MAPFILE_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAPFILE_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAPFILE_PARSER_TOKEN.sub(_mapfile_parser_replace, text)
