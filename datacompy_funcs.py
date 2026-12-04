"""مولّد تلقائياً — مكتبة datacompy لـ APL.

مكتبة datacompy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datacompy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATACOMPY_FUNCS = {
    "داتاكومبي_أساس_أساس_كومبار": "datacompy.base.BaseCompare",
    "داتاكومبي_أساس_أساس_كومبار_بويلد_ريبورت_بيانات": "datacompy.base.BaseCompare.build_report_data",
    "داتاكومبي_أساس_أساس_كومبار_دف_1_ونق_كولومنس": "datacompy.base.BaseCompare.df1_unq_columns",
    "داتاكومبي_أساس_أساس_كومبار_دف_2_ونق_كولومنس": "datacompy.base.BaseCompare.df2_unq_columns",
    "داتاكومبي_أساس_أساس_كومبار_ريبورت": "datacompy.base.BaseCompare.report",
    "داتاكومبي_أساس_أساس_كومبار_ريفيل_سينسيتيف_كولومنس": "datacompy.base.BaseCompare.reveal_sensitive_columns",
    "داتاكومبي_أساس_أساس_كومبار_سوبسيت": "datacompy.base.BaseCompare.subset",
    "داتاكومبي_أساس_أساس_كومبار_عدد_ماتشينج_روس": "datacompy.base.BaseCompare.count_matching_rows",
    "داتاكومبي_أساس_أساس_كومبار_عينة_ميسماتش": "datacompy.base.BaseCompare.sample_mismatch",
    "داتاكومبي_أساس_أساس_كومبار_فقط_اربط_كولومنس": "datacompy.base.BaseCompare.only_join_columns",
    "داتاكومبي_أساس_أساس_كومبار_كل_روس_وفيرلاب": "datacompy.base.BaseCompare.all_rows_overlap",
    "داتاكومبي_أساس_أساس_كومبار_كل_كولومنس_طابق": "datacompy.base.BaseCompare.all_columns_match",
    "داتاكومبي_أساس_أساس_كومبار_كل_ميسماتش": "datacompy.base.BaseCompare.all_mismatch",
    "داتاكومبي_أساس_أساس_كومبار_كولومنس_ويث_ميسماتشيس": "datacompy.base.BaseCompare.columns_with_mismatches",
    "داتاكومبي_أساس_أساس_كومبار_مطابقات": "datacompy.base.BaseCompare.matches",
    "داتاكومبي_أساس_أساس_كومبار_هيد_سينسيتيف_كولومنس": "datacompy.base.BaseCompare.hide_sensitive_columns",
    "داتاكومبي_أساس_أساس_كومبار_ينتيرسيكت_روس_طابق": "datacompy.base.BaseCompare.intersect_rows_match",
    "داتاكومبي_أساس_أساس_كومبار_ينتيرسيكت_كولومنس": "datacompy.base.BaseCompare.intersect_columns",
    "داتاكومبي_أساس_تيمب_كولومن_اسم": "datacompy.base.temp_column_name",
    "داتاكومبي_أساس_ثابت_ويدث_تابل": "datacompy.base.fixed_width_table",
    "داتاكومبي_أساس_جلب_كولومن_توليرانك": "datacompy.base.get_column_tolerance",
    "داتاكومبي_أساس_دف_إلى_نص": "datacompy.base.df_to_str",
    "داتاكومبي_أساس_ريبورت_إلى_هتمل": "datacompy.base.report_to_html",
    "داتاكومبي_أساس_ريندير": "datacompy.base.render",
    "داتاكومبي_أساس_ساف_هتمل_ريبورت": "datacompy.base.save_html_report",
    "داتاكومبي_أساس_فاليدات_توليرانك_باراميتير": "datacompy.base.validate_tolerance_parameter",
    "داتاكومبي_أساس_كولومن_حالة": "datacompy.base.ColumnStat",
    "داتاكومبي_بانداس_بانداس_كومبار": "datacompy.pandas.PandasCompare",
    "داتاكومبي_بانداس_بانداس_كومبار_دف_1_ونق_كولومنس": "datacompy.pandas.PandasCompare.df1_unq_columns",
    "داتاكومبي_بانداس_بانداس_كومبار_دف_2_ونق_كولومنس": "datacompy.pandas.PandasCompare.df2_unq_columns",
    "داتاكومبي_بانداس_بانداس_كومبار_سوبسيت": "datacompy.pandas.PandasCompare.subset",
    "داتاكومبي_بانداس_بانداس_كومبار_عدد_ماتشينج_روس": "datacompy.pandas.PandasCompare.count_matching_rows",
    "داتاكومبي_بانداس_بانداس_كومبار_عينة_ميسماتش": "datacompy.pandas.PandasCompare.sample_mismatch",
    "داتاكومبي_بانداس_بانداس_كومبار_كل_روس_وفيرلاب": "datacompy.pandas.PandasCompare.all_rows_overlap",
    "داتاكومبي_بانداس_بانداس_كومبار_كل_كولومنس_طابق": "datacompy.pandas.PandasCompare.all_columns_match",
    "داتاكومبي_بانداس_بانداس_كومبار_كل_ميسماتش": "datacompy.pandas.PandasCompare.all_mismatch",
    "داتاكومبي_بانداس_بانداس_كومبار_مطابقات": "datacompy.pandas.PandasCompare.matches",
    "داتاكومبي_بانداس_بانداس_كومبار_هيد_سينسيتيف_كولومنس": "datacompy.pandas.PandasCompare.hide_sensitive_columns",
    "داتاكومبي_بانداس_بانداس_كومبار_ينتيرسيكت_روس_طابق": "datacompy.pandas.PandasCompare.intersect_rows_match",
    "داتاكومبي_بانداس_بانداس_كومبار_ينتيرسيكت_كولومنس": "datacompy.pandas.PandasCompare.intersect_columns",
    "داتاكومبي_بانداس_جلب_ميرجيد_كولومنس": "datacompy.pandas.get_merged_columns",
    "داتاكومبي_بانداس_جينيرات_يد_ويثين_جمّع": "datacompy.pandas.generate_id_within_group",
    "داتاكومبي_بانداس_كالكولات_أقصى_ديف": "datacompy.pandas.calculate_max_diff",
    "داتاكومبي_بانداس_كولومنس_يكوال": "datacompy.pandas.columns_equal",
    "داتاكومبي_بولارس_بولارس_كومبار": "datacompy.polars.PolarsCompare",
    "داتاكومبي_بولارس_بولارس_كومبار_دف_1_ونق_كولومنس": "datacompy.polars.PolarsCompare.df1_unq_columns",
    "داتاكومبي_بولارس_بولارس_كومبار_دف_2_ونق_كولومنس": "datacompy.polars.PolarsCompare.df2_unq_columns",
    "داتاكومبي_بولارس_بولارس_كومبار_سوبسيت": "datacompy.polars.PolarsCompare.subset",
    "داتاكومبي_بولارس_بولارس_كومبار_عدد_ماتشينج_روس": "datacompy.polars.PolarsCompare.count_matching_rows",
    "داتاكومبي_بولارس_بولارس_كومبار_عينة_ميسماتش": "datacompy.polars.PolarsCompare.sample_mismatch",
    "داتاكومبي_بولارس_بولارس_كومبار_كل_روس_وفيرلاب": "datacompy.polars.PolarsCompare.all_rows_overlap",
    "داتاكومبي_بولارس_بولارس_كومبار_كل_كولومنس_طابق": "datacompy.polars.PolarsCompare.all_columns_match",
    "داتاكومبي_بولارس_بولارس_كومبار_كل_ميسماتش": "datacompy.polars.PolarsCompare.all_mismatch",
    "داتاكومبي_بولارس_بولارس_كومبار_مطابقات": "datacompy.polars.PolarsCompare.matches",
    "داتاكومبي_بولارس_بولارس_كومبار_هيد_سينسيتيف_كولومنس": "datacompy.polars.PolarsCompare.hide_sensitive_columns",
    "داتاكومبي_بولارس_بولارس_كومبار_ينتيرسيكت_روس_طابق": "datacompy.polars.PolarsCompare.intersect_rows_match",
    "داتاكومبي_بولارس_بولارس_كومبار_ينتيرسيكت_كولومنس": "datacompy.polars.PolarsCompare.intersect_columns",
    "داتاكومبي_بولارس_جلب_ميرجيد_كولومنس": "datacompy.polars.get_merged_columns",
    "داتاكومبي_بولارس_جينيرات_يد_ويثين_جمّع": "datacompy.polars.generate_id_within_group",
    "داتاكومبي_بولارس_كولومنس_يكوال": "datacompy.polars.columns_equal",
    "داتاكومبي_ريبورت_رو_سوماري": "datacompy.report.RowSummary",
    "داتاكومبي_ريبورت_ريبورت_بيانات": "datacompy.report.ReportData",
    "داتاكومبي_ريبورت_ريبورت_بيانات_إلى_قاموس": "datacompy.report.ReportData.to_dict",
    "داتاكومبي_ريبورت_ريبورت_بيانات_إلى_هتمل": "datacompy.report.ReportData.to_html",
    "داتاكومبي_ريبورت_ريبورت_بيانات_ريندير": "datacompy.report.ReportData.render",
    "داتاكومبي_ريبورت_ريبورت_بيانات_ساف": "datacompy.report.ReportData.save",
    "داتاكومبي_ريبورت_فريد_روس_بيانات": "datacompy.report.UniqueRowsData",
    "داتاكومبي_ريبورت_كولومن_سوماري": "datacompy.report.ColumnSummary",
    "داتاكومبي_ريبورت_كولومن_كومباريسون": "datacompy.report.ColumnComparison",
    "داتاكومبي_ريبورت_ميسماتش_إحصاءات": "datacompy.report.MismatchStats",
    "داتاكومبي_ريبورت_ميسماتش_حالة": "datacompy.report.MismatchStat",
    "داتاكومبي_سبارك_جلب_ميرجيد_كولومنس": "datacompy.spark.get_merged_columns",
    "داتاكومبي_سبارك_ديسيمال_كومباراتور": "datacompy.spark.decimal_comparator",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار": "datacompy.spark.SparkSQLCompare",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_دف_1_ونق_كولومنس": "datacompy.spark.SparkSQLCompare.df1_unq_columns",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_دف_2_ونق_كولومنس": "datacompy.spark.SparkSQLCompare.df2_unq_columns",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_سوبسيت": "datacompy.spark.SparkSQLCompare.subset",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_عدد_ماتشينج_روس": "datacompy.spark.SparkSQLCompare.count_matching_rows",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_عينة_ميسماتش": "datacompy.spark.SparkSQLCompare.sample_mismatch",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_كل_روس_وفيرلاب": "datacompy.spark.SparkSQLCompare.all_rows_overlap",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_كل_كولومنس_طابق": "datacompy.spark.SparkSQLCompare.all_columns_match",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_كل_ميسماتش": "datacompy.spark.SparkSQLCompare.all_mismatch",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_مطابقات": "datacompy.spark.SparkSQLCompare.matches",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_هيد_سينسيتيف_كولومنس": "datacompy.spark.SparkSQLCompare.hide_sensitive_columns",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_ينتيرسيكت_روس_طابق": "datacompy.spark.SparkSQLCompare.intersect_rows_match",
    "داتاكومبي_سبارك_سبارك_SQL_كومبار_ينتيرسيكت_كولومنس": "datacompy.spark.SparkSQLCompare.intersect_columns",
    "داتاكومبي_سبارك_كالكولات_أقصى_ديف": "datacompy.spark.calculate_max_diff",
    "داتاكومبي_سبارك_كالكولات_نول_ديف": "datacompy.spark.calculate_null_diff",
    "داتاكومبي_سبارك_كولومنس_يكوال": "datacompy.spark.columns_equal",
    "داتاكومبي_كلي_اوتبوت_برينت_خطأ": "datacompy.cli.output.print_error",
    "داتاكومبي_كلي_اوتبوت_برينت_وارنينج": "datacompy.cli.output.print_warning",
    "داتاكومبي_كلي_اوتبوت_ريندير": "datacompy.cli.output.render",
    "داتاكومبي_كلي_اوتبوت_يميت": "datacompy.cli.output.emit",
    "داتاكومبي_كلي_بارسير_اربط_كولومن_جمّع": "datacompy.cli.parser.join_column_group",
    "داتاكومبي_كلي_بارسير_افتراضي_داتاسيت_اسم": "datacompy.cli.parser.default_dataset_name",
    "داتاكومبي_كلي_بارسير_باكاج_فيرسيون": "datacompy.cli.parser.package_version",
    "داتاكومبي_كلي_بارسير_بويلد_بارسير": "datacompy.cli.parser.build_parser",
    "داتاكومبي_كلي_بارسير_توليرانك": "datacompy.cli.parser.tolerance",
    "داتاكومبي_كلي_بارسير_سينجل_حرف": "datacompy.cli.parser.single_char",
    "داتاكومبي_كلي_بارسير_فيل_ديفاولتس": "datacompy.cli.parser.fill_defaults",
    "داتاكومبي_كلي_بارسير_نون_نيجاتيف_صحيح": "datacompy.cli.parser.non_negative_int",
    "داتاكومبي_كلي_بارسير_وبت": "datacompy.cli.parser.Opt",
    "داتاكومبي_كلي_بارسير_وبت_ريسولفيد": "datacompy.cli.parser.Opt.resolved",
    "داتاكومبي_كلي_بارسير_وبت_قيمة": "datacompy.cli.parser.Opt.value",
    "داتاكومبي_كلي_بارسير_وبت_واس_جيفين": "datacompy.cli.parser.Opt.was_given",
    "داتاكومبي_كلي_باكيندس_CLI_باكيند": "datacompy.cli.backends.CLIBackend",
    "داتاكومبي_كلي_باكيندس_CLI_باكيند_افتح_سيسيون": "datacompy.cli.backends.CLIBackend.open_session",
    "داتاكومبي_كلي_باكيندس_CLI_باكيند_بويلد": "datacompy.cli.backends.CLIBackend.build",
    "داتاكومبي_كلي_باكيندس_CLI_باكيند_حمّل": "datacompy.cli.backends.CLIBackend.load",
    "داتاكومبي_كلي_باكيندس_بانداس_باكيند": "datacompy.cli.backends.PandasBackend",
    "داتاكومبي_كلي_باكيندس_بانداس_باكيند_حمّل": "datacompy.cli.backends.PandasBackend.load",
    "داتاكومبي_كلي_باكيندس_بولارس_باكيند": "datacompy.cli.backends.PolarsBackend",
    "داتاكومبي_كلي_باكيندس_بولارس_باكيند_حمّل": "datacompy.cli.backends.PolarsBackend.load",
    "داتاكومبي_كلي_باكيندس_سبارك_باكيند": "datacompy.cli.backends.SparkBackend",
    "داتاكومبي_كلي_باكيندس_سبارك_باكيند_افتح_سيسيون": "datacompy.cli.backends.SparkBackend.open_session",
    "داتاكومبي_كلي_باكيندس_سبارك_باكيند_بويلد": "datacompy.cli.backends.SparkBackend.build",
    "داتاكومبي_كلي_باكيندس_سبارك_باكيند_حمّل": "datacompy.cli.backends.SparkBackend.load",
    "داتاكومبي_كلي_باكيندس_سنوفلاك_باكيند": "datacompy.cli.backends.SnowflakeBackend",
    "داتاكومبي_كلي_باكيندس_سنوفلاك_باكيند_افتح_سيسيون": "datacompy.cli.backends.SnowflakeBackend.open_session",
    "داتاكومبي_كلي_باكيندس_سنوفلاك_باكيند_بويلد": "datacompy.cli.backends.SnowflakeBackend.build",
    "داتاكومبي_كلي_باكيندس_سنوفلاك_باكيند_حمّل": "datacompy.cli.backends.SnowflakeBackend.load",
    "داتاكومبي_كلي_باكيندس_سوسبيكت_ديليميتير": "datacompy.cli.backends.suspect_delimiter",
    "داتاكومبي_كلي_باكيندس_كومبار_كوارجس": "datacompy.cli.backends.compare_kwargs",
    "داتاكومبي_كلي_باكيندس_ينفير_ديليميتير": "datacompy.cli.backends.infer_delimiter",
    "داتاكومبي_كلي_باكيندس_ينفير_فورمات": "datacompy.cli.backends.infer_format",
    "داتاكومبي_كلي_كومبار_شغّل_كومبار": "datacompy.cli.compare.run_compare",
    "داتاكومبي_كلي_كومبار_فاليدات_ارجومينتس": "datacompy.cli.compare.validate_arguments",
    "داتاكومبي_كلي_كومبار_ويثين_ثريشولد": "datacompy.cli.compare.within_threshold",
    "داتاكومبي_كلي_مين": "datacompy.cli.main",
    "داتاكومبي_كلي_يرورس_CLI_خطأ": "datacompy.cli.errors.CLIError",
    "داتاكومبي_كلي_يرورس_اوتبوت_خطأ": "datacompy.cli.errors.OutputError",
    "داتاكومبي_كلي_يرورس_باد_ارجس_خطأ": "datacompy.cli.errors.BadArgsError",
    "داتاكومبي_كلي_يرورس_حمّل_خطأ": "datacompy.cli.errors.LoadError",
    "داتاكومبي_كلي_يرورس_ميسينج_يكسترا_خطأ": "datacompy.cli.errors.MissingExtraError",
    "داتاكومبي_كومباراتور_أساس_أساس_كومباراتور": "datacompy.comparator.base.BaseComparator",
    "داتاكومبي_كومباراتور_أساس_أساس_كومباراتور_كومبار": "datacompy.comparator.base.BaseComparator.compare",
    "داتاكومبي_كومباراتور_اري_بانداس_اري_ليك_كومباراتور": "datacompy.comparator.array.PandasArrayLikeComparator",
    "داتاكومبي_كومباراتور_اري_بانداس_اري_ليك_كومباراتور_كومبار": "datacompy.comparator.array.PandasArrayLikeComparator.compare",
    "داتاكومبي_كومباراتور_اري_بولارس_اري_ليك_كومباراتور": "datacompy.comparator.array.PolarsArrayLikeComparator",
    "داتاكومبي_كومباراتور_اري_بولارس_اري_ليك_كومباراتور_كومبار": "datacompy.comparator.array.PolarsArrayLikeComparator.compare",
    "داتاكومبي_كومباراتور_اري_سبارك_اري_ليك_كومباراتور": "datacompy.comparator.array.SparkArrayLikeComparator",
    "داتاكومبي_كومباراتور_اري_سبارك_اري_ليك_كومباراتور_كومبار": "datacompy.comparator.array.SparkArrayLikeComparator.compare",
    "داتاكومبي_كومباراتور_اري_سنوفلاك_اري_ليك_كومباراتور": "datacompy.comparator.array.SnowflakeArrayLikeComparator",
    "داتاكومبي_كومباراتور_اري_سنوفلاك_اري_ليك_كومباراتور_كومبار": "datacompy.comparator.array.SnowflakeArrayLikeComparator.compare",
    "داتاكومبي_كومباراتور_بولين_بانداس_بولين_كومباراتور": "datacompy.comparator.boolean.PandasBooleanComparator",
    "داتاكومبي_كومباراتور_بولين_بانداس_بولين_كومباراتور_كومبار": "datacompy.comparator.boolean.PandasBooleanComparator.compare",
    "داتاكومبي_كومباراتور_بولين_بولارس_بولين_كومباراتور": "datacompy.comparator.boolean.PolarsBooleanComparator",
    "داتاكومبي_كومباراتور_بولين_بولارس_بولين_كومباراتور_كومبار": "datacompy.comparator.boolean.PolarsBooleanComparator.compare",
    "داتاكومبي_كومباراتور_بولين_سبارك_بولين_كومباراتور": "datacompy.comparator.boolean.SparkBooleanComparator",
    "داتاكومبي_كومباراتور_بولين_سبارك_بولين_كومباراتور_كومبار": "datacompy.comparator.boolean.SparkBooleanComparator.compare",
    "داتاكومبي_كومباراتور_بولين_سنوفلاك_بولين_كومباراتور": "datacompy.comparator.boolean.SnowflakeBooleanComparator",
    "داتاكومبي_كومباراتور_بولين_سنوفلاك_بولين_كومباراتور_كومبار": "datacompy.comparator.boolean.SnowflakeBooleanComparator.compare",
    "داتاكومبي_كومباراتور_نص_بانداس_كومبار_نص_اند_تاريخ_كولومنس": "datacompy.comparator.string.pandas_compare_string_and_date_columns",
    "داتاكومبي_كومباراتور_نص_بانداس_نص_كومباراتور": "datacompy.comparator.string.PandasStringComparator",
    "داتاكومبي_كومباراتور_نص_بانداس_نص_كومباراتور_كومبار": "datacompy.comparator.string.PandasStringComparator.compare",
    "داتاكومبي_كومباراتور_نص_بانداس_نورماليز_نص_كولومن": "datacompy.comparator.string.pandas_normalize_string_column",
    "داتاكومبي_كومباراتور_نص_بولارس_كومبار_نص_اند_تاريخ_كولومنس": "datacompy.comparator.string.polars_compare_string_and_date_columns",
    "داتاكومبي_كومباراتور_نص_بولارس_نص_كومباراتور": "datacompy.comparator.string.PolarsStringComparator",
    "داتاكومبي_كومباراتور_نص_بولارس_نص_كومباراتور_كومبار": "datacompy.comparator.string.PolarsStringComparator.compare",
    "داتاكومبي_كومباراتور_نص_بولارس_نورماليز_نص_كولومن": "datacompy.comparator.string.polars_normalize_string_column",
    "داتاكومبي_كومباراتور_نص_سبارك_نص_كومباراتور": "datacompy.comparator.string.SparkStringComparator",
    "داتاكومبي_كومباراتور_نص_سبارك_نص_كومباراتور_كومبار": "datacompy.comparator.string.SparkStringComparator.compare",
    "داتاكومبي_كومباراتور_نص_سبارك_نورماليز_نص_كولومن": "datacompy.comparator.string.spark_normalize_string_column",
    "داتاكومبي_كومباراتور_نص_سنوبارك_نورماليز_نص_كولومن": "datacompy.comparator.string.snowpark_normalize_string_column",
    "داتاكومبي_كومباراتور_نص_سنوفلاك_نص_كومباراتور": "datacompy.comparator.string.SnowflakeStringComparator",
    "داتاكومبي_كومباراتور_نص_سنوفلاك_نص_كومباراتور_كومبار": "datacompy.comparator.string.SnowflakeStringComparator.compare",
    "داتاكومبي_كومباراتور_نوميريك_بانداس_نوميريك_كومباراتور": "datacompy.comparator.numeric.PandasNumericComparator",
    "داتاكومبي_كومباراتور_نوميريك_بانداس_نوميريك_كومباراتور_كومبار": "datacompy.comparator.numeric.PandasNumericComparator.compare",
    "داتاكومبي_كومباراتور_نوميريك_بولارس_نوميريك_كومباراتور": "datacompy.comparator.numeric.PolarsNumericComparator",
    "داتاكومبي_كومباراتور_نوميريك_بولارس_نوميريك_كومباراتور_كومبار": "datacompy.comparator.numeric.PolarsNumericComparator.compare",
    "داتاكومبي_كومباراتور_نوميريك_ديسيمال_كومباراتور": "datacompy.comparator.numeric.decimal_comparator",
    "داتاكومبي_كومباراتور_نوميريك_سبارك_نوميريك_كومباراتور": "datacompy.comparator.numeric.SparkNumericComparator",
    "داتاكومبي_كومباراتور_نوميريك_سبارك_نوميريك_كومباراتور_كومبار": "datacompy.comparator.numeric.SparkNumericComparator.compare",
    "داتاكومبي_كومباراتور_نوميريك_سنوفلاك_نوميريك_كومباراتور": "datacompy.comparator.numeric.SnowflakeNumericComparator",
    "داتاكومبي_كومباراتور_نوميريك_سنوفلاك_نوميريك_كومباراتور_كومبار": "datacompy.comparator.numeric.SnowflakeNumericComparator.compare",
    "داتاكومبي_كومباراتور_وتيليتي_جلب_سبارك_فونكتيونس": "datacompy.comparator.utility.get_spark_functions",
    "داتاكومبي_كومباراتور_وتيليتي_جلب_سبارك_كولومن_دتيبيس": "datacompy.comparator.utility.get_spark_column_dtypes",
    "داتاكومبي_كومباراتور_وتيليتي_جلب_سبارك_نافذة": "datacompy.comparator.utility.get_spark_window",
    "داتاكومبي_كومباراتور_وتيليتي_جلب_سنوفلاك_كولومن_دتيبيس": "datacompy.comparator.utility.get_snowflake_column_dtypes",
    "داتاكومبي_كومباراتور_وتيليتي_هل_سبارك_كونيكت_داتافرام": "datacompy.comparator.utility.is_spark_connect_dataframe",
    "داتاكومبي_كومباراتور_وتيليتي_هل_سبارك_كونيكت_وبجيكت": "datacompy.comparator.utility.is_spark_connect_object",
    "داتاكومبي_وتيليتي_تشيك_مودول_افيلابل": "datacompy.utility.check_module_available",
}

DATACOMPY_CONSTS = {
    "داتاكومبي_أساس_TABLE_جوتير": "datacompy.base.TABLE_GUTTER",
    "داتاكومبي_أساس_TYPE_تشيكينج": "datacompy.base.TYPE_CHECKING",
    "داتاكومبي_كلي_بارسير_GROUP_INPUT": "datacompy.cli.parser.GROUP_INPUT",
    "داتاكومبي_كلي_بارسير_GROUP_JOIN": "datacompy.cli.parser.GROUP_JOIN",
    "داتاكومبي_كلي_بارسير_GROUP_اوتبوت": "datacompy.cli.parser.GROUP_OUTPUT",
    "داتاكومبي_كلي_بارسير_GROUP_باكيند": "datacompy.cli.parser.GROUP_BACKEND",
    "داتاكومبي_كلي_بارسير_GROUP_باكيند_سبيسيفيك": "datacompy.cli.parser.GROUP_BACKEND_SPECIFIC",
    "داتاكومبي_كلي_بارسير_GROUP_ريبورت": "datacompy.cli.parser.GROUP_REPORT",
    "داتاكومبي_كلي_بارسير_GROUP_كومباريسون": "datacompy.cli.parser.GROUP_COMPARISON",
    "داتاكومبي_كلي_بارسير_GROUP_نامينج": "datacompy.cli.parser.GROUP_NAMING",
    "داتاكومبي_كومباراتور_بولين_بيسبارك_بولين_TYPE": "datacompy.comparator.boolean.PYSPARK_BOOLEAN_TYPE",
    "داتاكومبي_كومباراتور_بولين_سنوفلاك_بولين_TYPE": "datacompy.comparator.boolean.SNOWFLAKE_BOOLEAN_TYPE",
    "داتاكومبي_كومباراتور_نص_افتراضي_VALUE": "datacompy.comparator.string.DEFAULT_VALUE",
}

IMPORT_MODULES = ['datacompy', 'datacompy.base', 'datacompy.cli', 'datacompy.cli.backends', 'datacompy.cli.compare', 'datacompy.cli.errors', 'datacompy.cli.output', 'datacompy.cli.parser', 'datacompy.comparator.array', 'datacompy.comparator.base', 'datacompy.comparator.boolean', 'datacompy.comparator.numeric', 'datacompy.comparator.string', 'datacompy.comparator.utility', 'datacompy.pandas', 'datacompy.polars', 'datacompy.report', 'datacompy.spark', 'datacompy.utility']
IMPORT_CHECK = r"(?<![\w.])(?:datacompy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATACOMPY_HELP = [
    "# datacompy - مكتبة datacompy للغة APL",
]

_DATACOMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datacompy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATACOMPY_CONSTS:
        return DATACOMPY_CONSTS[word]
    if word in DATACOMPY_FUNCS:
        return DATACOMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATACOMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATACOMPY_TOKEN.sub(_datacompy_replace, text)
