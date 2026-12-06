# مكتبة numpydantic للغة APL

مكتبة numpydantic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `numpydantic`.

## التثبيت

```
عمار مكتبة تحميل numpydantic
```

أو من داخل مشروعك:

```apl
استورد numpydantic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `numpydantic`، فلازم تكون متسطبة:

```
pip install numpydantic
```

## الكلمات اللي بتضيفها

**161 عنصراً عربياً** (الدوال: 155، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نومبيدانتيك_أنواع_ND_اري_نوع` | `numpydantic.types.NDArrayType` | دالة |
| `نومبيدانتيك_انوتاتيون_ND_اري_ستشيما` | `numpydantic.annotation.NDArraySchema` | دالة |
| `نومبيدانتيك_ستشيما_جلب_فاليدات_ينتيرفاك` | `numpydantic.schema.get_validate_interface` | دالة |
| `نومبيدانتيك_ستشيما_قائمة_من_ليستس_ستشيما` | `numpydantic.schema.list_of_lists_schema` | دالة |
| `نومبيدانتيك_ستشيما_ماك_جسون_ستشيما` | `numpydantic.schema.make_json_schema` | دالة |
| `نومبيدانتيك_سيرياليزاتيون_جسونيز_اري` | `numpydantic.serialization.jsonize_array` | دالة |
| `نومبيدانتيك_سيرياليزاتيون_ريلاتيف_مسار` | `numpydantic.serialization.relative_path` | دالة |
| `نومبيدانتيك_فاليداتيون_دتيب_فاليدات_دتيب` | `numpydantic.validation.dtype.validate_dtype` | دالة |
| `نومبيدانتيك_فاليداتيون_دتيب_هل_اتحاد` | `numpydantic.validation.dtype.is_union` | دالة |
| `نومبيدانتيك_فاليداتيون_شاب_شاب` | `numpydantic.validation.shape.Shape` | دالة |
| `نومبيدانتيك_فاليداتيون_شاب_شاب_ميتا` | `numpydantic.validation.shape.ShapeMeta` | دالة |
| `نومبيدانتيك_فاليداتيون_شاب_فاليدات_شاب_يكسبريسيون` | `numpydantic.validation.shape.validate_shape_expression` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_برينتابل_ميتا` | `numpydantic.vendor.nptyping.base_meta_classes.PrintableMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_سوبسكريبتابل_ميتا` | `numpydantic.vendor.nptyping.base_meta_classes.SubscriptableMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_فينال_ميتا` | `numpydantic.vendor.nptyping.base_meta_classes.FinalMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_كومبارابل_حسب_ارجس_ميتا` | `numpydantic.vendor.nptyping.base_meta_classes.ComparableByArgsMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_كونتينير_ميتا` | `numpydantic.vendor.nptyping.base_meta_classes.ContainerMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_ميب_تشيكابل_ميتا` | `numpydantic.vendor.nptyping.base_meta_classes.MaybeCheckableMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_ينكونستروكتابل_ميتا` | `numpydantic.vendor.nptyping.base_meta_classes.InconstructableMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_خطأ_NP_تيبينج_خطأ` | `numpydantic.vendor.nptyping.error.NPTypingError` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_خطأ_ديبيندينسي_خطأ` | `numpydantic.vendor.nptyping.error.DependencyError` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_خطأ_ينفاليد_D_نوع_خطأ` | `numpydantic.vendor.nptyping.error.InvalidDTypeError` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_خطأ_ينفاليد_ارجومينتس_خطأ` | `numpydantic.vendor.nptyping.error.InvalidArgumentsError` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_خطأ_ينفاليد_ستروكتور_خطأ` | `numpydantic.vendor.nptyping.error.InvalidStructureError` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_خطأ_ينفاليد_شاب_خطأ` | `numpydantic.vendor.nptyping.error.InvalidShapeError` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور` | `numpydantic.vendor.nptyping.structure.Structure` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_جلب_أنواع` | `numpydantic.vendor.nptyping.structure.Structure.get_types` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_جلب_ناميس` | `numpydantic.vendor.nptyping.structure.Structure.get_names` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_جلب_نوع` | `numpydantic.vendor.nptyping.structure.Structure.get_type` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_ميتا` | `numpydantic.vendor.nptyping.structure.StructureMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_يملك_ويلدكارد` | `numpydantic.vendor.nptyping.structure.Structure.has_wildcard` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_إنشاء_اسم_إلى_نوع_قاموس` | `numpydantic.vendor.nptyping.structure_expression.create_name_to_type_dict` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_تشيك_ستروكتور` | `numpydantic.vendor.nptyping.structure_expression.check_structure` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_تشيك_نوع_اسم` | `numpydantic.vendor.nptyping.structure_expression.check_type_name` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_تشيك_نوع_ناميس` | `numpydantic.vendor.nptyping.structure_expression.check_type_names` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_فاليدات_ستروكتور_يكسبريسيون` | `numpydantic.vendor.nptyping.structure_expression.validate_structure_expression` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_نورماليز_ستروكتور_يكسبريسيون` | `numpydantic.vendor.nptyping.structure_expression.normalize_structure_expression` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_شاب_شاب` | `numpydantic.vendor.nptyping.shape.Shape` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_شاب_شاب_ميتا` | `numpydantic.vendor.nptyping.shape.ShapeMeta` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_احذف_لابيلس` | `numpydantic.vendor.nptyping.shape_expression.remove_labels` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_جلب_ديمينسيونس` | `numpydantic.vendor.nptyping.shape_expression.get_dimensions` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_فاليدات_شاب_يكسبريسيون` | `numpydantic.vendor.nptyping.shape_expression.validate_shape_expression` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_نورماليز_شاب_يكسبريسيون` | `numpydantic.vendor.nptyping.shape_expression.normalize_shape_expression` | دالة |
| `نومبيدانتيك_فيندور_نبتيبينج_نبتيبينج_نوع_NP_تيبينج_نوع` | `numpydantic.vendor.nptyping.nptyping_type.NPTypingType` | دالة |
| `نومبيدانتيك_نداري_ND_اري` | `numpydantic.ndarray.NDArray` | دالة |
| `نومبيدانتيك_نداري_ND_اري_ميتا` | `numpydantic.ndarray.NDArrayMeta` | دالة |
| `نومبيدانتيك_يكسيبتيونس_تو_كثير_مطابقات_خطأ` | `numpydantic.exceptions.TooManyMatchesError` | دالة |
| `نومبيدانتيك_يكسيبتيونس_دتيب_خطأ` | `numpydantic.exceptions.DtypeError` | دالة |
| `نومبيدانتيك_يكسيبتيونس_شاب_خطأ` | `numpydantic.exceptions.ShapeError` | دالة |
| `نومبيدانتيك_يكسيبتيونس_طابق_خطأ` | `numpydantic.exceptions.MatchError` | دالة |
| `نومبيدانتيك_يكسيبتيونس_مارك_ميسماتش_خطأ` | `numpydantic.exceptions.MarkMismatchError` | دالة |
| `نومبيدانتيك_يكسيبتيونس_نو_طابق_خطأ` | `numpydantic.exceptions.NoMatchError` | دالة |
| `نومبيدانتيك_يكسيبتيونس_ينتيرفاك_خطأ` | `numpydantic.exceptions.InterfaceError` | دالة |
| `نومبيدانتيك_ينتيرفاك_تيبينج_كونستروكتور_سبيك` | `numpydantic.interface.typing.ConstructorSpec` | دالة |
| `نومبيدانتيك_ينتيرفاك_تيبينج_ينتيرفاك_تيبينج` | `numpydantic.interface.typing.InterfaceTyping` | دالة |
| `نومبيدانتيك_ينتيرفاك_تيبينج_ينتيرفاك_تيبينج_يميت_كونستروكتور_ساورك` | `numpydantic.interface.typing.InterfaceTyping.emit_constructor_source` | دالة |
| `نومبيدانتيك_ينتيرفاك_تيبينج_ينتيرفاك_تيبينج_يميت_يمبورتس` | `numpydantic.interface.typing.InterfaceTyping.emit_imports` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_تيبينج` | `numpydantic.interface.dask.DaskTyping` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_تيبينج_يميت_كونستروكتور_ساورك` | `numpydantic.interface.dask.DaskTyping.emit_constructor_source` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_تيبينج_يميت_يمبورتس` | `numpydantic.interface.dask.DaskTyping.emit_imports` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_جسون_قاموس` | `numpydantic.interface.dask.DaskJsonDict` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_جسون_قاموس_إلى_اري_ينبوت` | `numpydantic.interface.dask.DaskJsonDict.to_array_input` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك` | `numpydantic.interface.dask.DaskInterface` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_إلى_جسون` | `numpydantic.interface.dask.DaskInterface.to_json` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_تشيك` | `numpydantic.interface.dask.DaskInterface.check` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_جلب_وبجيكت_دتيب` | `numpydantic.interface.dask.DaskInterface.get_object_dtype` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_قبل_فاليداتيون` | `numpydantic.interface.dask.DaskInterface.before_validation` | دالة |
| `نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_ينابليد` | `numpydantic.interface.dask.DaskInterface.enabled` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_اري_مسار` | `numpydantic.interface.zarr.ZarrArrayPath` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_اري_مسار_افتح` | `numpydantic.interface.zarr.ZarrArrayPath.open` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_اري_مسار_فروم_يتيرابل` | `numpydantic.interface.zarr.ZarrArrayPath.from_iterable` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_تيبينج` | `numpydantic.interface.zarr.ZarrTyping` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_تيبينج_يميت_كونستروكتور_ساورك` | `numpydantic.interface.zarr.ZarrTyping.emit_constructor_source` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_تيبينج_يميت_يمبورتس` | `numpydantic.interface.zarr.ZarrTyping.emit_imports` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_جسون_قاموس` | `numpydantic.interface.zarr.ZarrJsonDict` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_جسون_قاموس_إلى_اري_ينبوت` | `numpydantic.interface.zarr.ZarrJsonDict.to_array_input` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك` | `numpydantic.interface.zarr.ZarrInterface` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_إلى_جسون` | `numpydantic.interface.zarr.ZarrInterface.to_json` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_تشيك` | `numpydantic.interface.zarr.ZarrInterface.check` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_جلب_دتيب` | `numpydantic.interface.zarr.ZarrInterface.get_dtype` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_قبل_فاليداتيون` | `numpydantic.interface.zarr.ZarrInterface.before_validation` | دالة |
| `نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_ينابليد` | `numpydantic.interface.zarr.ZarrInterface.enabled` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_بروكسي` | `numpydantic.interface.video.VideoProxy` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_بروكسي_أغلق` | `numpydantic.interface.video.VideoProxy.close` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_بروكسي_بروكسي_فور` | `numpydantic.interface.video.VideoProxy.proxy_for` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_جسون_قاموس` | `numpydantic.interface.video.VideoJsonDict` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_جسون_قاموس_إلى_اري_ينبوت` | `numpydantic.interface.video.VideoJsonDict.to_array_input` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك` | `numpydantic.interface.video.VideoInterface` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك_إلى_جسون` | `numpydantic.interface.video.VideoInterface.to_json` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك_تشيك` | `numpydantic.interface.video.VideoInterface.check` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك_قبل_فاليداتيون` | `numpydantic.interface.video.VideoInterface.before_validation` | دالة |
| `نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك_ينابليد` | `numpydantic.interface.video.VideoInterface.enabled` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_تيبينج` | `numpydantic.interface.numpy.NumpyTyping` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_تيبينج_يميت_كونستروكتور_ساورك` | `numpydantic.interface.numpy.NumpyTyping.emit_constructor_source` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_تيبينج_يميت_يمبورتس` | `numpydantic.interface.numpy.NumpyTyping.emit_imports` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_جسون_قاموس` | `numpydantic.interface.numpy.NumpyJsonDict` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_جسون_قاموس_إلى_اري_ينبوت` | `numpydantic.interface.numpy.NumpyJsonDict.to_array_input` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك` | `numpydantic.interface.numpy.NumpyInterface` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك_إلى_جسون` | `numpydantic.interface.numpy.NumpyInterface.to_json` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك_تشيك` | `numpydantic.interface.numpy.NumpyInterface.check` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك_قبل_فاليداتيون` | `numpydantic.interface.numpy.NumpyInterface.before_validation` | دالة |
| `نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك_ينابليد` | `numpydantic.interface.numpy.NumpyInterface.enabled` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_اري_مسار` | `numpydantic.interface.hdf5.H5ArrayPath` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي` | `numpydantic.interface.hdf5.H5Proxy` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_أغلق` | `numpydantic.interface.hdf5.H5Proxy.close` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_اري_يكسيستس` | `numpydantic.interface.hdf5.H5Proxy.array_exists` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_افتح` | `numpydantic.interface.hdf5.H5Proxy.open` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_بروكسي_فور` | `numpydantic.interface.hdf5.H5Proxy.proxy_for` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_فروم_ه_5_اري` | `numpydantic.interface.hdf5.H5Proxy.from_h5array` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_جسون_قاموس` | `numpydantic.interface.hdf5.H5JsonDict` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_جسون_قاموس_إلى_اري_ينبوت` | `numpydantic.interface.hdf5.H5JsonDict.to_array_input` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك` | `numpydantic.interface.hdf5.H5Interface` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_إلى_جسون` | `numpydantic.interface.hdf5.H5Interface.to_json` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_تشيك` | `numpydantic.interface.hdf5.H5Interface.check` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_جلب_دتيب` | `numpydantic.interface.hdf5.H5Interface.get_dtype` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_قبل_فاليداتيون` | `numpydantic.interface.hdf5.H5Interface.before_validation` | دالة |
| `نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_ينابليد` | `numpydantic.interface.hdf5.H5Interface.enabled` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_بروكسي` | `numpydantic.interface.interface.Proxy` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_بروكسي_بروكسي_فور` | `numpydantic.interface.interface.Proxy.proxy_for` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس` | `numpydantic.interface.interface.JsonDict` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_إلى_اري_ينبوت` | `numpydantic.interface.interface.JsonDict.to_array_input` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_ريسولف_بيثون_يدينتيفير` | `numpydantic.interface.interface.JsonDict.resolve_python_identifier` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_ريشاب_ينبوت` | `numpydantic.interface.interface.JsonDict.reshape_input` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_كاست_وبجيكتس` | `numpydantic.interface.interface.JsonDict.cast_objects` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_هاندل_ينبوت` | `numpydantic.interface.interface.JsonDict.handle_input` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_هل_فاليد` | `numpydantic.interface.interface.JsonDict.is_valid` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ماركيد_جسون` | `numpydantic.interface.interface.MarkedJson` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ماركيد_جسون_تري_كاست` | `numpydantic.interface.interface.MarkedJson.try_cast` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك` | `numpydantic.interface.interface.Interface` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_إلى_جسون` | `numpydantic.interface.interface.Interface.to_json` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_بعد_فاليدات_دتيب` | `numpydantic.interface.interface.Interface.after_validate_dtype` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_بعد_فاليداتيون` | `numpydantic.interface.interface.Interface.after_validation` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_تشيك` | `numpydantic.interface.interface.Interface.check` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_جلب_دتيب` | `numpydantic.interface.interface.Interface.get_dtype` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_جلب_شاب` | `numpydantic.interface.interface.Interface.get_shape` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_جلب_وبجيكت_دتيب` | `numpydantic.interface.interface.Interface.get_object_dtype` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ديسيرياليز` | `numpydantic.interface.interface.Interface.deserialize` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ريتورن_أنواع` | `numpydantic.interface.interface.Interface.return_types` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ريس_فور_دتيب` | `numpydantic.interface.interface.Interface.raise_for_dtype` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ريس_فور_شاب` | `numpydantic.interface.interface.Interface.raise_for_shape` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_طابق` | `numpydantic.interface.interface.Interface.match` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_طابق_اوتبوت` | `numpydantic.interface.interface.Interface.match_output` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_طابق_مارك` | `numpydantic.interface.interface.Interface.match_mark` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_فاليدات` | `numpydantic.interface.interface.Interface.validate` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_فاليدات_دتيب` | `numpydantic.interface.interface.Interface.validate_dtype` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_فاليدات_شاب` | `numpydantic.interface.interface.Interface.validate_shape` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_قبل_فاليداتيون` | `numpydantic.interface.interface.Interface.before_validation` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك` | `numpydantic.interface.interface.InterfaceMark` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك_جسون` | `numpydantic.interface.interface.Interface.mark_json` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك_طابق_حسب_اسم` | `numpydantic.interface.interface.InterfaceMark.match_by_name` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك_هل_فاليد` | `numpydantic.interface.interface.InterfaceMark.is_valid` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك_ينتيرفاك` | `numpydantic.interface.interface.Interface.mark_interface` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ينابليد` | `numpydantic.interface.interface.Interface.enabled` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ينبوت_أنواع` | `numpydantic.interface.interface.Interface.input_types` | دالة |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ينتيرفاسيس` | `numpydantic.interface.interface.Interface.interfaces` | دالة |
| `نومبيدانتيك_ستشيما_TYPE_تشيكينج` | `numpydantic.schema.TYPE_CHECKING` | ثابت |
| `نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_TYPE_تشيكينج` | `numpydantic.vendor.nptyping.structure_expression.TYPE_CHECKING` | ثابت |
| `نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_TYPE_تشيكينج` | `numpydantic.vendor.nptyping.shape_expression.TYPE_CHECKING` | ثابت |
| `نومبيدانتيك_نداري_TYPE_تشيكينج` | `numpydantic.ndarray.TYPE_CHECKING` | ثابت |
| `نومبيدانتيك_ينتيرفاك_نومبي_ينابليد` | `numpydantic.interface.numpy.ENABLED` | ثابت |
| `نومبيدانتيك_ينتيرفاك_ينتيرفاك_TYPE_تشيكينج` | `numpydantic.interface.interface.TYPE_CHECKING` | ثابت |
