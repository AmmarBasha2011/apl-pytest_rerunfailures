# مكتبة pytest_rerunfailures للغة APL

مكتبة pytest_rerunfailures للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_rerunfailures`.

## التثبيت

```
عمار مكتبة تحميل pytest_rerunfailures
```

أو من داخل مشروعك:

```apl
استورد pytest_rerunfailures
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_rerunfailures`، فلازم تكون متسطبة:

```
pip install pytest-rerunfailures
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 44، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_ريرونفيلوريس_X_ديست_هوكس` | `pytest_rerunfailures.XDistHooks` | دالة |
| `بيتيست_ريرونفيلوريس_X_ديست_هوكس_بيتيست_رونتيست_لوجريبورت` | `pytest_rerunfailures.XDistHooks.pytest_runtest_logreport` | دالة |
| `بيتيست_ريرونفيلوريس_X_ديست_هوكس_بيتيست_سيسيونستارت` | `pytest_rerunfailures.XDistHooks.pytest_sessionstart` | دالة |
| `بيتيست_ريرونفيلوريس_X_ديست_هوكس_بيتيست_كونفيجور_نود` | `pytest_rerunfailures.XDistHooks.pytest_configure_node` | دالة |
| `بيتيست_ريرونفيلوريس_X_ديست_هوكس_بيتيست_هاندليكراشيتيم` | `pytest_rerunfailures.XDistHooks.pytest_handlecrashitem` | دالة |
| `بيتيست_ريرونفيلوريس_بيتيست_ادوبتيون` | `pytest_rerunfailures.pytest_addoption` | دالة |
| `بيتيست_ريرونفيلوريس_بيتيست_تيرمينال_سوماري` | `pytest_rerunfailures.pytest_terminal_summary` | دالة |
| `بيتيست_ريرونفيلوريس_بيتيست_رونتيست_بروتوكول` | `pytest_rerunfailures.pytest_runtest_protocol` | دالة |
| `بيتيست_ريرونفيلوريس_بيتيست_رونتيست_تيردون` | `pytest_rerunfailures.pytest_runtest_teardown` | دالة |
| `بيتيست_ريرونفيلوريس_بيتيست_رونتيست_ماكيريبورت` | `pytest_rerunfailures.pytest_runtest_makereport` | دالة |
| `بيتيست_ريرونفيلوريس_بيتيست_ريبورت_تيستستاتوس` | `pytest_rerunfailures.pytest_report_teststatus` | دالة |
| `بيتيست_ريرونفيلوريس_بيتيست_سيسيونفينيش` | `pytest_rerunfailures.pytest_sessionfinish` | دالة |
| `بيتيست_ريرونفيلوريس_بيتيست_كونفيجور` | `pytest_rerunfailures.pytest_configure` | دالة |
| `بيتيست_ريرونفيلوريس_تشيك_خيارات` | `pytest_rerunfailures.check_options` | دالة |
| `بيتيست_ريرونفيلوريس_جلب_ريرونس_تأخير` | `pytest_rerunfailures.get_reruns_delay` | دالة |
| `بيتيست_ريرونفيلوريس_جلب_ريرونس_تأخير_باكوف_عامل` | `pytest_rerunfailures.get_reruns_delay_backoff_factor` | دالة |
| `بيتيست_ريرونفيلوريس_جلب_ريرونس_شرط` | `pytest_rerunfailures.get_reruns_condition` | دالة |
| `بيتيست_ريرونفيلوريس_جلب_ريرونس_عدد` | `pytest_rerunfailures.get_reruns_count` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB` | `pytest_rerunfailures.StatusDB` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB_أضف_تيست_فيلور` | `pytest_rerunfailures.StatusDB.add_test_failure` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB_تري_ينكريمينت_سويت_ريرونس` | `pytest_rerunfailures.StatusDB.try_increment_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB_جلب_تيست_ريرونس` | `pytest_rerunfailures.StatusDB.get_test_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB_جلب_تيست_فيلوريس` | `pytest_rerunfailures.StatusDB.get_test_failures` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB_جلب_سويت_ريرونس` | `pytest_rerunfailures.StatusDB.get_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB_ديكريمينت_سويت_ريرونس` | `pytest_rerunfailures.StatusDB.decrement_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB_ضبط_تيست_ريرونس` | `pytest_rerunfailures.StatusDB.set_test_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_ستاتوس_DB_ينكريمينت_سويت_ريرونس` | `pytest_rerunfailures.StatusDB.increment_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_سوكيت_DB` | `pytest_rerunfailures.SocketDB` | دالة |
| `بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB` | `pytest_rerunfailures.ServerStatusDB` | دالة |
| `بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_تري_ينكريمينت_سويت_ريرونس` | `pytest_rerunfailures.ServerStatusDB.try_increment_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_جلب_سويت_ريرونس` | `pytest_rerunfailures.ServerStatusDB.get_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_ديكريمينت_سويت_ريرونس` | `pytest_rerunfailures.ServerStatusDB.decrement_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_شغّل_سيرفير` | `pytest_rerunfailures.ServerStatusDB.run_server` | دالة |
| `بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_شغّل_كونيكتيون` | `pytest_rerunfailures.ServerStatusDB.run_connection` | دالة |
| `بيتيست_ريرونفيلوريس_سيرفير_ستاتوس_DB_ينكريمينت_سويت_ريرونس` | `pytest_rerunfailures.ServerStatusDB.increment_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_شو_ريرون` | `pytest_rerunfailures.show_rerun` | دالة |
| `بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB` | `pytest_rerunfailures.ClientStatusDB` | دالة |
| `بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB_تري_ينكريمينت_سويت_ريرونس` | `pytest_rerunfailures.ClientStatusDB.try_increment_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB_جلب_سويت_ريرونس` | `pytest_rerunfailures.ClientStatusDB.get_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB_ديكريمينت_سويت_ريرونس` | `pytest_rerunfailures.ClientStatusDB.decrement_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_كلينت_ستاتوس_DB_ينكريمينت_سويت_ريرونس` | `pytest_rerunfailures.ClientStatusDB.increment_suite_reruns` | دالة |
| `بيتيست_ريرونفيلوريس_هل_ماستير` | `pytest_rerunfailures.is_master` | دالة |
| `بيتيست_ريرونفيلوريس_وركس_ويث_كورينت_كسديست` | `pytest_rerunfailures.works_with_current_xdist` | دالة |
| `بيتيست_ريرونفيلوريس_يفالوات_شرط` | `pytest_rerunfailures.evaluate_condition` | دالة |
| `بيتيست_ريرونفيلوريس_HAS_بيتيست_NODE_ID` | `pytest_rerunfailures.HAS_PYTEST_NODE_ID` | ثابت |
| `بيتيست_ريرونفيلوريس_HAS_بيتيست_هاندليكراشيتيم` | `pytest_rerunfailures.HAS_PYTEST_HANDLECRASHITEM` | ثابت |
| `بيتيست_ريرونفيلوريس_ONLY_RERUN_DESC` | `pytest_rerunfailures.ONLY_RERUN_DESC` | ثابت |
| `بيتيست_ريرونفيلوريس_RERUN_يكسيبت_DESC` | `pytest_rerunfailures.RERUN_EXCEPT_DESC` | ثابت |
| `بيتيست_ريرونفيلوريس_ريرونس_DELAY_DESC` | `pytest_rerunfailures.RERUNS_DELAY_DESC` | ثابت |
| `بيتيست_ريرونفيلوريس_ريرونس_DELAY_باكوف_عامل_DESC` | `pytest_rerunfailures.RERUNS_DELAY_BACKOFF_FACTOR_DESC` | ثابت |
| `بيتيست_ريرونفيلوريس_ريرونس_DESC` | `pytest_rerunfailures.RERUNS_DESC` | ثابت |
