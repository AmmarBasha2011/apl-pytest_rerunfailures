"""مولّد تلقائياً — مكتبة pytest_rerunfailures لـ APL.

مكتبة pytest_rerunfailures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_rerunfailures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RERUNFAILURES_FUNCS = {
    "بيتيست_ريرونفيلوريس_X_ديست_هوكس": "pytest_rerunfailures.XDistHooks",
    "بيتيست_ريرونفيلوريس_X_ديست_هوكس_بيتيست_رونتيست_لوجريبورت": "pytest_rerunfailures.XDistHooks.pytest_runtest_logreport",
    "بيتيست_ريرونفيلوريس_X_ديست_هوكس_بيتيست_سيسيونستارت": "pytest_rerunfailures.XDistHooks.pytest_sessionstart",
    "بيتيست_ريرونفيلوريس_X_ديست_هوكس_بيتيست_كونفيجور_نود": "pytest_rerunfailures.XDistHooks.pytest_configure_node",
    "بيتيست_ريرونفيلوريس_X_ديست_هوكس_بيتيست_هاندليكراشيتيم": "pytest_rerunfailures.XDistHooks.pytest_handlecrashitem",
    "بيتيست_ريرونفيلوريس_بيتيست_ادوبتيون": "pytest_rerunfailures.pytest_addoption",
    "بيتيست_ريرونفيلوريس_بيتيست_تيرمينال_سوماري": "pytest_rerunfailures.pytest_terminal_summary",
    "بيتيست_ريرونفيلوريس_بيتيست_رونتيست_بروتوكول": "pytest_rerunfailures.pytest_runtest_protocol",
    "بيتيست_ريرونفيلوريس_بيتيست_رونتيست_تيردون": "pytest_rerunfailures.pytest_runtest_teardown",
    "بيتيست_ريرونفيلوريس_بيتيست_رونتيست_ماكيريبورت": "pytest_rerunfailures.pytest_runtest_makereport",
    "بيتيست_ريرونفيلوريس_بيتيست_ريبورت_تيستستاتوس": "pytest_rerunfailures.pytest_report_teststatus",
    "بيتيست_ريرونفيلوريس_بيتيست_سيسيونفينيش": "pytest_rerunfailures.pytest_sessionfinish",
    "بيتيست_ريرونفيلوريس_بيتيست_كونفيجور": "pytest_rerunfailures.pytest_configure",
    "بيتيست_ريرونفيلوريس_تشيك_خيارات": "pytest_rerunfailures.check_options",
    "بيتيست_ريرونفيلوريس_جلب_ريرونس_تأخير": "pytest_rerunfailures.get_reruns_delay",
    "بيتيست_ريرونفيلوريس_جلب_ريرونس_تأخير_باكوف_عامل": "pytest_rerunfailures.get_reruns_delay_backoff_factor",
    "بيتيست_ريرونفيلوريس_جلب_ريرونس_شرط": "pytest_rerunfailures.get_reruns_condition",
    "بيتيست_ريرونفيلوريس_جلب_ريرونس_عدد": "pytest_rerunfailures.get_reruns_count",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB": "pytest_rerunfailures.StatusDB",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB_أضف_تيست_فيلور": "pytest_rerunfailures.StatusDB.add_test_failure",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB_تري_ينكريمينت_سويت_ريرونس": "pytest_rerunfailures.StatusDB.try_increment_suite_reruns",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB_جلب_تيست_ريرونس": "pytest_rerunfailures.StatusDB.get_test_reruns",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB_جلب_تيست_فيلوريس": "pytest_rerunfailures.StatusDB.get_test_failures",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB_جلب_سويت_ريرونس": "pytest_rerunfailures.StatusDB.get_suite_reruns",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB_ديكريمينت_سويت_ريرونس": "pytest_rerunfailures.StatusDB.decrement_suite_reruns",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB_ضبط_تيست_ريرونس": "pytest_rerunfailures.StatusDB.set_test_reruns",
    "بيتيست_ريرونفيلوريس_ستاتوس_DB_ينكريمينت_سويت_ريرونس": "pytest_rerunfailures.StatusDB.increment_suite_reruns",
    "بيتيست_ريرونفيلوريس_سوكيت_DB": "pytest_rerunfailures.SocketDB",
    "بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB": "pytest_rerunfailures.ServerStatusDB",
    "بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_تري_ينكريمينت_سويت_ريرونس": "pytest_rerunfailures.ServerStatusDB.try_increment_suite_reruns",
    "بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_جلب_سويت_ريرونس": "pytest_rerunfailures.ServerStatusDB.get_suite_reruns",
    "بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_ديكريمينت_سويت_ريرونس": "pytest_rerunfailures.ServerStatusDB.decrement_suite_reruns",
    "بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_شغّل_سيرفير": "pytest_rerunfailures.ServerStatusDB.run_server",
    "بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_شغّل_كونيكتيون": "pytest_rerunfailures.ServerStatusDB.run_connection",
    "بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_ينكريمينت_سويت_ريرونس": "pytest_rerunfailures.ServerStatusDB.increment_suite_reruns",
    "بيتيست_ريرونفيلوريس_شو_ريرون": "pytest_rerunfailures.show_rerun",
    "بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB": "pytest_rerunfailures.ClientStatusDB",
    "بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB_تري_ينكريمينت_سويت_ريرونس": "pytest_rerunfailures.ClientStatusDB.try_increment_suite_reruns",
    "بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB_جلب_سويت_ريرونس": "pytest_rerunfailures.ClientStatusDB.get_suite_reruns",
    "بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB_ديكريمينت_سويت_ريرونس": "pytest_rerunfailures.ClientStatusDB.decrement_suite_reruns",
    "بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB_ينكريمينت_سويت_ريرونس": "pytest_rerunfailures.ClientStatusDB.increment_suite_reruns",
    "بيتيست_ريرونفيلوريس_هل_ماستير": "pytest_rerunfailures.is_master",
    "بيتيست_ريرونفيلوريس_وركس_ويث_كورينت_كسديست": "pytest_rerunfailures.works_with_current_xdist",
    "بيتيست_ريرونفيلوريس_يفالوات_شرط": "pytest_rerunfailures.evaluate_condition",
}

PYTEST_RERUNFAILURES_CONSTS = {
    "بيتيست_ريرونفيلوريس_HAS_بيتيست_NODE_ID": "pytest_rerunfailures.HAS_PYTEST_NODE_ID",
    "بيتيست_ريرونفيلوريس_HAS_بيتيست_هاندليكراشيتيم": "pytest_rerunfailures.HAS_PYTEST_HANDLECRASHITEM",
    "بيتيست_ريرونفيلوريس_ONLY_RERUN_DESC": "pytest_rerunfailures.ONLY_RERUN_DESC",
    "بيتيست_ريرونفيلوريس_RERUN_يكسيبت_DESC": "pytest_rerunfailures.RERUN_EXCEPT_DESC",
    "بيتيست_ريرونفيلوريس_ريرونس_DELAY_DESC": "pytest_rerunfailures.RERUNS_DELAY_DESC",
    "بيتيست_ريرونفيلوريس_ريرونس_DELAY_باكوف_عامل_DESC": "pytest_rerunfailures.RERUNS_DELAY_BACKOFF_FACTOR_DESC",
    "بيتيست_ريرونفيلوريس_ريرونس_DESC": "pytest_rerunfailures.RERUNS_DESC",
}

IMPORT_MODULES = ['pytest_rerunfailures']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_rerunfailures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RERUNFAILURES_HELP = [
    "# pytest_rerunfailures - مكتبة pytest_rerunfailures للغة APL",
]

_PYTEST_RERUNFAILURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_rerunfailures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RERUNFAILURES_CONSTS:
        return PYTEST_RERUNFAILURES_CONSTS[word]
    if word in PYTEST_RERUNFAILURES_FUNCS:
        return PYTEST_RERUNFAILURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RERUNFAILURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RERUNFAILURES_TOKEN.sub(_pytest_rerunfailures_replace, text)
