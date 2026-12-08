"""مولّد تلقائياً — مكتبة bitgravityzone لـ APL.

مكتبة bitgravityzone للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bitgravityzone، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITGRAVITYZONE_FUNCS = {
    "بيتجرافيتيزون_كلينت_جرافيتي_زون": "bitgravityzone.client.GravityZone",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_إنشاء_اكاونت": "bitgravityzone.client.GravityZone.create_account",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_إنشاء_باكاج": "bitgravityzone.client.GravityZone.create_package",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_إنشاء_ريبورت": "bitgravityzone.client.GravityZone.create_report",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_إنشاء_سكان_يندبوينت": "bitgravityzone.client.GravityZone.create_scan_endpoint",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_إنشاء_كومباني": "bitgravityzone.client.GravityZone.create_company",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_إنشاء_مينتينانك_نافذة": "bitgravityzone.client.GravityZone.create_maintenance_window",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_احذف_اكاونت": "bitgravityzone.client.GravityZone.delete_account",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_احذف_باكاج": "bitgravityzone.client.GravityZone.delete_package",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_احذف_ريبورت": "bitgravityzone.client.GravityZone.delete_report",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_احذف_كومباني": "bitgravityzone.client.GravityZone.delete_company",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_احذف_مينتينانك_نافذة": "bitgravityzone.client.GravityZone.delete_maintenance_window",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_احذف_يندبوينت": "bitgravityzone.client.GravityZone.delete_endpoint",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_استدعاء": "bitgravityzone.client.GravityZone.call",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_اسيجن_مينتينانك_نافذة": "bitgravityzone.client.GravityZone.assign_maintenance_window",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_باجينات": "bitgravityzone.client.GravityZone.paginate",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_تيست_بوش_يفينت": "bitgravityzone.client.GravityZone.test_push_event",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جد_كومبانيس_حسب_اسم": "bitgravityzone.client.GravityZone.find_companies_by_name",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_ابي_مفتاح_ديتيلس": "bitgravityzone.client.GravityZone.get_api_key_details",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_اكاونت_ديتيل": "bitgravityzone.client.GravityZone.get_account_detail",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_اكاونتس": "bitgravityzone.client.GravityZone.get_accounts",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_باكاج": "bitgravityzone.client.GravityZone.get_package",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_باكاجيس": "bitgravityzone.client.GravityZone.get_packages",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_بوش_سيتينجس": "bitgravityzone.client.GravityZone.get_push_settings",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_بوليسي": "bitgravityzone.client.GravityZone.get_policy",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_بوليسيس": "bitgravityzone.client.GravityZone.get_policies",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_روت_كونتينيرس": "bitgravityzone.client.GravityZone.get_root_containers",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_ريبورت_لينكس": "bitgravityzone.client.GravityZone.get_report_links",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_ريبورتس": "bitgravityzone.client.GravityZone.get_reports",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_سكان_تاسكس": "bitgravityzone.client.GravityZone.get_scan_tasks",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_كوستوم_جراوبس": "bitgravityzone.client.GravityZone.get_custom_groups",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_كومباني": "bitgravityzone.client.GravityZone.get_company",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_كومباني_حسب_وسير": "bitgravityzone.client.GravityZone.get_company_by_user",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_كومبانيس": "bitgravityzone.client.GravityZone.get_companies",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_ليسينسيس": "bitgravityzone.client.GravityZone.get_licenses",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_مينتينانك_نافذة": "bitgravityzone.client.GravityZone.get_maintenance_window",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_مينتينانك_نوافذ": "bitgravityzone.client.GravityZone.get_maintenance_windows",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_نوتيفيكاتيونس_سيتينجس": "bitgravityzone.client.GravityZone.get_notifications_settings",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_نيتورك_ينفينتوري": "bitgravityzone.client.GravityZone.get_network_inventory",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_يندبوينت": "bitgravityzone.client.GravityZone.get_endpoint",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_يندبوينتس": "bitgravityzone.client.GravityZone.get_endpoints",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_جلب_ينستالاتيون_لينكس": "bitgravityzone.client.GravityZone.get_installation_links",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_حدّث_اكاونت_باسورد": "bitgravityzone.client.GravityZone.update_account_password",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_حدّث_تارجيت_يدس_اكاونت": "bitgravityzone.client.GravityZone.update_target_ids_account",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_حدّث_كومباني": "bitgravityzone.client.GravityZone.update_company",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_حدّث_ليسينس": "bitgravityzone.client.GravityZone.update_license",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_حدّث_مينتينانك_نافذة": "bitgravityzone.client.GravityZone.update_maintenance_window",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_سوسبيند_كومباني": "bitgravityzone.client.GravityZone.suspend_company",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_ضبط_بوش_سيتينجس": "bitgravityzone.client.GravityZone.set_push_settings",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_ضبط_ليسينس": "bitgravityzone.client.GravityZone.set_license",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_ضبط_نوتيفيكاتيونس_سيتينجس": "bitgravityzone.client.GravityZone.set_notifications_settings",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_فعّل_كومباني": "bitgravityzone.client.GravityZone.activate_company",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_وناسيجن_مينتينانك_نافذة": "bitgravityzone.client.GravityZone.unassign_maintenance_window",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_يكسبورت_بوليسيس": "bitgravityzone.client.GravityZone.export_policies",
    "بيتجرافيتيزون_كلينت_جرافيتي_زون_يمبورت_بوليسيس": "bitgravityzone.client.GravityZone.import_policies",
    "بيتجرافيتيزون_موديلس_اكاونت_رول": "bitgravityzone.models.AccountRole",
    "بيتجرافيتيزون_موديلس_باكاج": "bitgravityzone.models.Package",
    "بيتجرافيتيزون_موديلس_باكاج_نوع": "bitgravityzone.models.PackageType",
    "بيتجرافيتيزون_يكسيبتيونس_اوثوريزاتيون_خطأ": "bitgravityzone.exceptions.AuthorizationError",
    "بيتجرافيتيزون_يكسيبتيونس_اوثينتيكاتيون_خطأ": "bitgravityzone.exceptions.AuthenticationError",
    "بيتجرافيتيزون_يكسيبتيونس_جرافيتي_زون_استثناء": "bitgravityzone.exceptions.GravityZoneException",
    "بيتجرافيتيزون_يكسيبتيونس_جسون_ربك_خطأ": "bitgravityzone.exceptions.JsonRpcError",
    "بيتجرافيتيزون_يكسيبتيونس_ريس_خطأ": "bitgravityzone.exceptions.raise_error",
    "بيتجرافيتيزون_يكسيبتيونس_كلينت_خطأ": "bitgravityzone.exceptions.ClientError",
    "بيتجرافيتيزون_يكسيبتيونس_ميثود_نوت_فاوند": "bitgravityzone.exceptions.MethodNotFound",
    "بيتجرافيتيزون_يكسيبتيونس_ينفاليد_بارامس": "bitgravityzone.exceptions.InvalidParams",
}

BITGRAVITYZONE_CONSTS = {
    "بيتجرافيتيزون_كلينت_TYPE_تشيكينج": "bitgravityzone.client.TYPE_CHECKING",
    "بيتجرافيتيزون_موديلس_اكاونت_رول_بارتنير": "bitgravityzone.models.AccountRole.PARTNER",
    "بيتجرافيتيزون_موديلس_اكاونت_رول_ريبورتير": "bitgravityzone.models.AccountRole.REPORTER",
    "بيتجرافيتيزون_موديلس_اكاونت_رول_كوستوم": "bitgravityzone.models.AccountRole.CUSTOM",
    "بيتجرافيتيزون_موديلس_اكاونت_رول_كومباني_ADMIN": "bitgravityzone.models.AccountRole.COMPANY_ADMIN",
    "بيتجرافيتيزون_موديلس_اكاونت_رول_نيتورك_ADMIN": "bitgravityzone.models.AccountRole.NETWORK_ADMIN",
    "بيتجرافيتيزون_موديلس_باكاج_نوع_سيكوريتي_فيرتوال_ابليانك": "bitgravityzone.models.PackageType.SECURITY_VIRTUAL_APPLIANCE",
    "بيتجرافيتيزون_موديلس_باكاج_نوع_يندبوينت_سيكوريتي_TOOLS": "bitgravityzone.models.PackageType.ENDPOINT_SECURITY_TOOLS",
    "بيتجرافيتيزون_يكسيبتيونس_جسون_ربك_خطأ_PARSE_ERROR": "bitgravityzone.exceptions.JsonRpcError.PARSE_ERROR",
    "بيتجرافيتيزون_يكسيبتيونس_جسون_ربك_خطأ_سيرفير_ERROR": "bitgravityzone.exceptions.JsonRpcError.SERVER_ERROR",
    "بيتجرافيتيزون_يكسيبتيونس_جسون_ربك_خطأ_ميثود_NOT_FOUND": "bitgravityzone.exceptions.JsonRpcError.METHOD_NOT_FOUND",
    "بيتجرافيتيزون_يكسيبتيونس_جسون_ربك_خطأ_ينفاليد_بارامس": "bitgravityzone.exceptions.JsonRpcError.INVALID_PARAMS",
    "بيتجرافيتيزون_يكسيبتيونس_جسون_ربك_خطأ_ينفاليد_ريكويست": "bitgravityzone.exceptions.JsonRpcError.INVALID_REQUEST",
}

IMPORT_MODULES = ['bitgravityzone', 'bitgravityzone.client', 'bitgravityzone.exceptions', 'bitgravityzone.models']
IMPORT_CHECK = r"(?<![\w.])(?:bitgravityzone)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITGRAVITYZONE_HELP = [
    "# bitgravityzone - مكتبة bitgravityzone للغة APL",
]

_BITGRAVITYZONE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bitgravityzone_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITGRAVITYZONE_CONSTS:
        return BITGRAVITYZONE_CONSTS[word]
    if word in BITGRAVITYZONE_FUNCS:
        return BITGRAVITYZONE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITGRAVITYZONE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITGRAVITYZONE_TOKEN.sub(_bitgravityzone_replace, text)
