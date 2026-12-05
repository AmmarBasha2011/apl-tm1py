# مكتبة tm1py للغة APL

مكتبة TM1py للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `TM1py`.

## التثبيت

```
عمار مكتبة تحميل tm1py
```

أو من داخل مشروعك:

```apl
استورد TM1py
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `TM1py`، فلازم تكون متسطبة:

```
pip install TM1py
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 57، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك` | `TM1py.Services.FileService.FileService` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_إنشاء` | `TM1py.Services.FileService.FileService.create` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_إنشاء_فولدير` | `TM1py.Services.FileService.FileService.create_folder` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_احذف` | `TM1py.Services.FileService.FileService.delete` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب` | `TM1py.Services.FileService.FileService.get` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب_كل_ناميس` | `TM1py.Services.FileService.FileService.get_all_names` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_جلب_ناميس` | `TM1py.Services.FileService.FileService.get_names` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_حدّث` | `TM1py.Services.FileService.FileService.update` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_حدّث_ور_إنشاء` | `TM1py.Services.FileService.FileService.update_or_create` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_سيرتش_نص_ين_اسم` | `TM1py.Services.FileService.FileService.search_string_in_name` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_يكسيستس` | `TM1py.Services.FileService.FileService.exists` | دالة |
| `TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك` | `TM1py.Services.ObjectService.ObjectService` | دالة |
| `TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك_ديتيرمين_اكتوال_وبجيكت_اسم` | `TM1py.Services.ObjectService.ObjectService.determine_actual_object_name` | دالة |
| `TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك_سوجيست_فريد_وبجيكت_اسم` | `TM1py.Services.ObjectService.ObjectService.suggest_unique_object_name` | دالة |
| `TM_1_بي_وبجيكتس_TM_1_وبجيكت_TM_1_وبجيكت` | `TM1py.Objects.TM1Object.TM1Object` | دالة |
| `TM_1_بي_وبجيكتس_اكسيس_عرض_اكسيس_سيليكتيون` | `TM1py.Objects.Axis.ViewAxisSelection` | دالة |
| `TM_1_بي_وبجيكتس_اكسيس_عرض_تيتل_سيليكتيون` | `TM1py.Objects.Axis.ViewTitleSelection` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت` | `TM1py.Objects.GitProject.TM1Project` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_أضف_تاسك` | `TM1py.Objects.GitProject.TM1Project.add_task` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_أضف_ديبلويمينت` | `TM1py.Objects.GitProject.TM1Project.add_deployment` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_أضف_يجنور` | `TM1py.Objects.GitProject.TM1Project.add_ignore` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_أضف_يجنور_يكسيبتيونس` | `TM1py.Objects.GitProject.TM1Project.add_ignore_exceptions` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_احذف_تاسك` | `TM1py.Objects.GitProject.TM1Project.remove_task` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_احذف_ديبلويمينت` | `TM1py.Objects.GitProject.TM1Project.remove_deployment` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_احذف_يجنور` | `TM1py.Objects.GitProject.TM1Project.remove_ignore` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_تاسك` | `TM1py.Objects.GitProject.TM1ProjectTask` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_تاسك_فروم_قاموس` | `TM1py.Objects.GitProject.TM1ProjectTask.from_dict` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_تاسك_كونستروكت_بودي` | `TM1py.Objects.GitProject.TM1ProjectTask.construct_body` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_تضمين_كل_اتريبوت_ديمينسيونس` | `TM1py.Objects.GitProject.TM1Project.include_all_attribute_dimensions` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_ديبلويمينت` | `TM1py.Objects.GitProject.TM1ProjectDeployment` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_ديبلويمينت_فروم_قاموس` | `TM1py.Objects.GitProject.TM1ProjectDeployment.from_dict` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_ديبلويمينت_كونستروكت_بودي` | `TM1py.Objects.GitProject.TM1ProjectDeployment.construct_body` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_فروم_جسون` | `TM1py.Objects.GitProject.TM1Project.from_json` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_فروم_قاموس` | `TM1py.Objects.GitProject.TM1Project.from_dict` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_TM_1_بروجيكت_فروم_ملف` | `TM1py.Objects.GitProject.TM1Project.from_file` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بروجيكت_كلين_نول_تيرمس` | `TM1py.Objects.GitProject.clean_null_terms` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بلان_جيت_بلان` | `TM1py.Objects.GitPlan.GitPlan` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بلان_جيت_بوش_بلان` | `TM1py.Objects.GitPlan.GitPushPlan` | دالة |
| `TM_1_بي_وبجيكتس_جيت_بلان_جيت_بول_بلان` | `TM1py.Objects.GitPlan.GitPullPlan` | دالة |
| `TM_1_بي_وبجيكتس_جيت_جيت` | `TM1py.Objects.Git.Git` | دالة |
| `TM_1_بي_وبجيكتس_جيت_جيت_فروم_قاموس` | `TM1py.Objects.Git.Git.from_dict` | دالة |
| `TM_1_بي_وبجيكتس_جيت_ريموت_جيت_ريموت` | `TM1py.Objects.GitRemote.GitRemote` | دالة |
| `TM_1_بي_وبجيكتس_جيت_كوميت_جيت_كوميت` | `TM1py.Objects.GitCommit.GitCommit` | دالة |
| `TM_1_بي_وبجيكتس_ديناميك_بروبيرتيس_ميكسين_ديناميك_بروبيرتيس_ميكسين` | `TM1py.Objects.DynamicPropertiesMixin.DynamicPropertiesMixin` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_اكتب_بارتيال_فيلور_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyWritePartialFailureException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_اكتب_فيلور_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyWriteFailureException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_بيرميسيون_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyPermissionException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_ريست_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyRestException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_فيرسيون_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyVersionException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_فيرسيون_ديبريكاتيون_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyVersionDeprecationException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_مهلة` | `TM1py.Exceptions.Exceptions.TM1pyTimeout` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نوت_ادمين_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyNotAdminException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نوت_بيانات_ادمين_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyNotDataAdminException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نوت_سيكوريتي_ادمين_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyNotSecurityAdminException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نوت_وبس_ادمين_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyNotOpsAdminException` | دالة |
| `TM_1_بي_يكسيبتيونس_يكسيبتيونس_TM_1_بي_نيتورك_استثناء` | `TM1py.Exceptions.Exceptions.TM1pyNetworkException` | دالة |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_MPU_ريكويريد_فيرسيون` | `TM1py.Services.FileService.FileService.MPU_REQUIRED_VERSION` | ثابت |
| `TM_1_بي_سيرفيسيس_ملف_سيرفيك_ملف_سيرفيك_سوبفولدير_ريكويريد_فيرسيون` | `TM1py.Services.FileService.FileService.SUBFOLDER_REQUIRED_VERSION` | ثابت |
| `TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك_ساندبوكس_ديمينسيون` | `TM1py.Services.ObjectService.ObjectService.SANDBOX_DIMENSION` | ثابت |
| `TM_1_بي_سيرفيسيس_وبجيكت_سيرفيك_وبجيكت_سيرفيك_يليمينت_اتريبوتيس_بريفيكس` | `TM1py.Services.ObjectService.ObjectService.ELEMENT_ATTRIBUTES_PREFIX` | ثابت |
| `TM_1_بي_وبجيكتس_TM_1_وبجيكت_TM_1_وبجيكت_ساندبوكس_ديمينسيون` | `TM1py.Objects.TM1Object.TM1Object.SANDBOX_DIMENSION` | ثابت |
