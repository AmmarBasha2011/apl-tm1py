"""مولّد تلقائياً — مكتبة tm1py لـ APL.

مكتبة TM1py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية TM1py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TM1PY_FUNCS = {
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك": "TM1py.Services.FileService.FileService",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_إنشاء": "TM1py.Services.FileService.FileService.create",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_إنشاء_فولدير": "TM1py.Services.FileService.FileService.create_folder",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_احذف": "TM1py.Services.FileService.FileService.delete",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب": "TM1py.Services.FileService.FileService.get",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب_كل_ناميس": "TM1py.Services.FileService.FileService.get_all_names",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب_ناميس": "TM1py.Services.FileService.FileService.get_names",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_حدّث": "TM1py.Services.FileService.FileService.update",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_حدّث_ور_إنشاء": "TM1py.Services.FileService.FileService.update_or_create",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_سيرتش_نص_ين_اسم": "TM1py.Services.FileService.FileService.search_string_in_name",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_يكسيستس": "TM1py.Services.FileService.FileService.exists",
    "TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك": "TM1py.Services.ObjectService.ObjectService",
    "TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك_ديتيرمين_اكتوال_وبجيكت_اسم": "TM1py.Services.ObjectService.ObjectService.determine_actual_object_name",
    "TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك_سوجيست_فريد_وبجيكت_اسم": "TM1py.Services.ObjectService.ObjectService.suggest_unique_object_name",
    "TM_1_بي_وبجيكتس_TM_1_وبجيكت_TM_1_وبجيكت": "TM1py.Objects.TM1Object.TM1Object",
    "TM_1_بي_وبجيكتس_اكسيس_عرض_اكسيس_سيليكتيون": "TM1py.Objects.Axis.ViewAxisSelection",
    "TM_1_بي_وبجيكتس_اكسيس_عرض_تيتل_سيليكتيون": "TM1py.Objects.Axis.ViewTitleSelection",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت": "TM1py.Objects.GitProject.TM1Project",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_أضف_تاسك": "TM1py.Objects.GitProject.TM1Project.add_task",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_أضف_ديبلويمينت": "TM1py.Objects.GitProject.TM1Project.add_deployment",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_أضف_يجنور": "TM1py.Objects.GitProject.TM1Project.add_ignore",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_أضف_يجنور_يكسيبتيونس": "TM1py.Objects.GitProject.TM1Project.add_ignore_exceptions",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_احذف_تاسك": "TM1py.Objects.GitProject.TM1Project.remove_task",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_احذف_ديبلويمينت": "TM1py.Objects.GitProject.TM1Project.remove_deployment",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_احذف_يجنور": "TM1py.Objects.GitProject.TM1Project.remove_ignore",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_تاسك": "TM1py.Objects.GitProject.TM1ProjectTask",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_تاسك_فروم_قاموس": "TM1py.Objects.GitProject.TM1ProjectTask.from_dict",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_تاسك_كونستروكت_بودي": "TM1py.Objects.GitProject.TM1ProjectTask.construct_body",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_تضمين_كل_اتريبوت_ديمينسيونس": "TM1py.Objects.GitProject.TM1Project.include_all_attribute_dimensions",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_ديبلويمينت": "TM1py.Objects.GitProject.TM1ProjectDeployment",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_ديبلويمينت_فروم_قاموس": "TM1py.Objects.GitProject.TM1ProjectDeployment.from_dict",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_ديبلويمينت_كونستروكت_بودي": "TM1py.Objects.GitProject.TM1ProjectDeployment.construct_body",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_فروم_جسون": "TM1py.Objects.GitProject.TM1Project.from_json",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_فروم_قاموس": "TM1py.Objects.GitProject.TM1Project.from_dict",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_فروم_ملف": "TM1py.Objects.GitProject.TM1Project.from_file",
    "TM_1_بي_وبجيكتس_جيت_بروجيكت_كلين_نول_تيرمس": "TM1py.Objects.GitProject.clean_null_terms",
    "TM_1_بي_وبجيكتس_جيت_بلان_جيت_بلان": "TM1py.Objects.GitPlan.GitPlan",
    "TM_1_بي_وبجيكتس_جيت_بلان_جيت_بوش_بلان": "TM1py.Objects.GitPlan.GitPushPlan",
    "TM_1_بي_وبجيكتس_جيت_بلان_جيت_بول_بلان": "TM1py.Objects.GitPlan.GitPullPlan",
    "TM_1_بي_وبجيكتس_جيت_جيت": "TM1py.Objects.Git.Git",
    "TM_1_بي_وبجيكتس_جيت_جيت_فروم_قاموس": "TM1py.Objects.Git.Git.from_dict",
    "TM_1_بي_وبجيكتس_جيت_ريموت_جيت_ريموت": "TM1py.Objects.GitRemote.GitRemote",
    "TM_1_بي_وبجيكتس_جيت_كوميت_جيت_كوميت": "TM1py.Objects.GitCommit.GitCommit",
    "TM_1_بي_وبجيكتس_ديناميك_بروبيرتيس_ميكسين_ديناميك_بروبيرتيس_ميكسين": "TM1py.Objects.DynamicPropertiesMixin.DynamicPropertiesMixin",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_استثناء": "TM1py.Exceptions.Exceptions.TM1pyException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_اكتب_بارتيال_فيلور_استثناء": "TM1py.Exceptions.Exceptions.TM1pyWritePartialFailureException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_اكتب_فيلور_استثناء": "TM1py.Exceptions.Exceptions.TM1pyWriteFailureException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_بيرميسيون_استثناء": "TM1py.Exceptions.Exceptions.TM1pyPermissionException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_ريست_استثناء": "TM1py.Exceptions.Exceptions.TM1pyRestException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_فيرسيون_استثناء": "TM1py.Exceptions.Exceptions.TM1pyVersionException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_فيرسيون_ديبريكاتيون_استثناء": "TM1py.Exceptions.Exceptions.TM1pyVersionDeprecationException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_مهلة": "TM1py.Exceptions.Exceptions.TM1pyTimeout",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نوت_ادمين_استثناء": "TM1py.Exceptions.Exceptions.TM1pyNotAdminException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نوت_بيانات_ادمين_استثناء": "TM1py.Exceptions.Exceptions.TM1pyNotDataAdminException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نوت_سيكوريتي_ادمين_استثناء": "TM1py.Exceptions.Exceptions.TM1pyNotSecurityAdminException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نوت_وبس_ادمين_استثناء": "TM1py.Exceptions.Exceptions.TM1pyNotOpsAdminException",
    "TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نيتورك_استثناء": "TM1py.Exceptions.Exceptions.TM1pyNetworkException",
}

TM1PY_CONSTS = {
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_MPU_ريكويريد_فيرسيون": "TM1py.Services.FileService.FileService.MPU_REQUIRED_VERSION",
    "TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_سوبفولدير_ريكويريد_فيرسيون": "TM1py.Services.FileService.FileService.SUBFOLDER_REQUIRED_VERSION",
    "TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك_ساندبوكس_ديمينسيون": "TM1py.Services.ObjectService.ObjectService.SANDBOX_DIMENSION",
    "TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك_يليمينت_اتريبوتيس_بريفيكس": "TM1py.Services.ObjectService.ObjectService.ELEMENT_ATTRIBUTES_PREFIX",
    "TM_1_بي_وبجيكتس_TM_1_وبجيكت_TM_1_وبجيكت_ساندبوكس_ديمينسيون": "TM1py.Objects.TM1Object.TM1Object.SANDBOX_DIMENSION",
}

IMPORT_MODULES = ['TM1py', 'TM1py.Exceptions.Exceptions', 'TM1py.Objects.Annotation', 'TM1py.Objects.Application', 'TM1py.Objects.Axis', 'TM1py.Objects.Chore', 'TM1py.Objects.ChoreFrequency', 'TM1py.Objects.ChoreStartTime', 'TM1py.Objects.ChoreTask', 'TM1py.Objects.Cube', 'TM1py.Objects.Dimension', 'TM1py.Objects.DynamicPropertiesMixin', 'TM1py.Objects.Element', 'TM1py.Objects.ElementAttribute', 'TM1py.Objects.Git', 'TM1py.Objects.GitCommit', 'TM1py.Objects.GitPlan', 'TM1py.Objects.GitProject', 'TM1py.Objects.GitRemote', 'TM1py.Objects.Hierarchy', 'TM1py.Objects.MDXView', 'TM1py.Objects.NativeView', 'TM1py.Objects.Process', 'TM1py.Objects.ProcessDebugBreakpoint', 'TM1py.Objects.Rules', 'TM1py.Objects.Sandbox', 'TM1py.Objects.Server', 'TM1py.Objects.Subset', 'TM1py.Objects.TM1Object', 'TM1py.Objects.User', 'TM1py.Objects.View', 'TM1py.Services.AnnotationService', 'TM1py.Services.ApplicationService', 'TM1py.Services.AuditLogService', 'TM1py.Services.CellService', 'TM1py.Services.ChoreService', 'TM1py.Services.ConfigurationService', 'TM1py.Services.CubeService', 'TM1py.Services.DimensionService', 'TM1py.Services.ElementService', 'TM1py.Services.FileService', 'TM1py.Services.GitService', 'TM1py.Services.HierarchyService', 'TM1py.Services.JobService', 'TM1py.Services.LoggerService', 'TM1py.Services.ManageService', 'TM1py.Services.MessageLogService', 'TM1py.Services.MetricService', 'TM1py.Services.MonitoringService', 'TM1py.Services.ObjectService', 'TM1py.Services.PowerBiService', 'TM1py.Services.ProcessService', 'TM1py.Services.RestService', 'TM1py.Services.SandboxService', 'TM1py.Services.SecurityService', 'TM1py.Services.ServerService', 'TM1py.Services.SessionService', 'TM1py.Services.SubsetService', 'TM1py.Services.TM1Service', 'TM1py.Services.ThreadService', 'TM1py.Services.TransactionLogService', 'TM1py.Services.UserService', 'TM1py.Services.ViewService', 'TM1py.Utils.MDXUtils', 'TM1py.Utils.Utils']
IMPORT_CHECK = r"(?<![\w.])(?:TM1py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TM1PY_HELP = [
    "# tm1py - مكتبة TM1py للغة APL",
]

_TM1PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tm1py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TM1PY_CONSTS:
        return TM1PY_CONSTS[word]
    if word in TM1PY_FUNCS:
        return TM1PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TM1PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TM1PY_TOKEN.sub(_tm1py_replace, text)
