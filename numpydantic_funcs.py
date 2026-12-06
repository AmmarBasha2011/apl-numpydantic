"""مولّد تلقائياً — مكتبة numpydantic لـ APL.

مكتبة numpydantic — مكتبة numpydantic للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية numpydantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUMPYDANTIC_FUNCS = {
    "نومبيدانتيك_أنواع_ND_اري_نوع": "numpydantic.types.NDArrayType",
    "نومبيدانتيك_انوتاتيون_ND_اري_ستشيما": "numpydantic.annotation.NDArraySchema",
    "نومبيدانتيك_ستشيما_جلب_فاليدات_ينتيرفاك": "numpydantic.schema.get_validate_interface",
    "نومبيدانتيك_ستشيما_قائمة_من_ليستس_ستشيما": "numpydantic.schema.list_of_lists_schema",
    "نومبيدانتيك_ستشيما_ماك_جسون_ستشيما": "numpydantic.schema.make_json_schema",
    "نومبيدانتيك_سيرياليزاتيون_جسونيز_اري": "numpydantic.serialization.jsonize_array",
    "نومبيدانتيك_سيرياليزاتيون_ريلاتيف_مسار": "numpydantic.serialization.relative_path",
    "نومبيدانتيك_فاليداتيون_دتيب_فاليدات_دتيب": "numpydantic.validation.dtype.validate_dtype",
    "نومبيدانتيك_فاليداتيون_دتيب_هل_اتحاد": "numpydantic.validation.dtype.is_union",
    "نومبيدانتيك_فاليداتيون_شاب_شاب": "numpydantic.validation.shape.Shape",
    "نومبيدانتيك_فاليداتيون_شاب_شاب_ميتا": "numpydantic.validation.shape.ShapeMeta",
    "نومبيدانتيك_فاليداتيون_شاب_فاليدات_شاب_يكسبريسيون": "numpydantic.validation.shape.validate_shape_expression",
    "نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_برينتابل_ميتا": "numpydantic.vendor.nptyping.base_meta_classes.PrintableMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_سوبسكريبتابل_ميتا": "numpydantic.vendor.nptyping.base_meta_classes.SubscriptableMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_فينال_ميتا": "numpydantic.vendor.nptyping.base_meta_classes.FinalMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_كومبارابل_حسب_ارجس_ميتا": "numpydantic.vendor.nptyping.base_meta_classes.ComparableByArgsMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_كونتينير_ميتا": "numpydantic.vendor.nptyping.base_meta_classes.ContainerMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_ميب_تشيكابل_ميتا": "numpydantic.vendor.nptyping.base_meta_classes.MaybeCheckableMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_أساس_ميتا_كلاسيس_ينكونستروكتابل_ميتا": "numpydantic.vendor.nptyping.base_meta_classes.InconstructableMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_خطأ_NP_تيبينج_خطأ": "numpydantic.vendor.nptyping.error.NPTypingError",
    "نومبيدانتيك_فيندور_نبتيبينج_خطأ_ديبيندينسي_خطأ": "numpydantic.vendor.nptyping.error.DependencyError",
    "نومبيدانتيك_فيندور_نبتيبينج_خطأ_ينفاليد_D_نوع_خطأ": "numpydantic.vendor.nptyping.error.InvalidDTypeError",
    "نومبيدانتيك_فيندور_نبتيبينج_خطأ_ينفاليد_ارجومينتس_خطأ": "numpydantic.vendor.nptyping.error.InvalidArgumentsError",
    "نومبيدانتيك_فيندور_نبتيبينج_خطأ_ينفاليد_ستروكتور_خطأ": "numpydantic.vendor.nptyping.error.InvalidStructureError",
    "نومبيدانتيك_فيندور_نبتيبينج_خطأ_ينفاليد_شاب_خطأ": "numpydantic.vendor.nptyping.error.InvalidShapeError",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور": "numpydantic.vendor.nptyping.structure.Structure",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_جلب_أنواع": "numpydantic.vendor.nptyping.structure.Structure.get_types",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_جلب_ناميس": "numpydantic.vendor.nptyping.structure.Structure.get_names",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_جلب_نوع": "numpydantic.vendor.nptyping.structure.Structure.get_type",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_ميتا": "numpydantic.vendor.nptyping.structure.StructureMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_ستروكتور_يملك_ويلدكارد": "numpydantic.vendor.nptyping.structure.Structure.has_wildcard",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_إنشاء_اسم_إلى_نوع_قاموس": "numpydantic.vendor.nptyping.structure_expression.create_name_to_type_dict",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_تشيك_ستروكتور": "numpydantic.vendor.nptyping.structure_expression.check_structure",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_تشيك_نوع_اسم": "numpydantic.vendor.nptyping.structure_expression.check_type_name",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_تشيك_نوع_ناميس": "numpydantic.vendor.nptyping.structure_expression.check_type_names",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_فاليدات_ستروكتور_يكسبريسيون": "numpydantic.vendor.nptyping.structure_expression.validate_structure_expression",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_نورماليز_ستروكتور_يكسبريسيون": "numpydantic.vendor.nptyping.structure_expression.normalize_structure_expression",
    "نومبيدانتيك_فيندور_نبتيبينج_شاب_شاب": "numpydantic.vendor.nptyping.shape.Shape",
    "نومبيدانتيك_فيندور_نبتيبينج_شاب_شاب_ميتا": "numpydantic.vendor.nptyping.shape.ShapeMeta",
    "نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_احذف_لابيلس": "numpydantic.vendor.nptyping.shape_expression.remove_labels",
    "نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_جلب_ديمينسيونس": "numpydantic.vendor.nptyping.shape_expression.get_dimensions",
    "نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_فاليدات_شاب_يكسبريسيون": "numpydantic.vendor.nptyping.shape_expression.validate_shape_expression",
    "نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_نورماليز_شاب_يكسبريسيون": "numpydantic.vendor.nptyping.shape_expression.normalize_shape_expression",
    "نومبيدانتيك_فيندور_نبتيبينج_نبتيبينج_نوع_NP_تيبينج_نوع": "numpydantic.vendor.nptyping.nptyping_type.NPTypingType",
    "نومبيدانتيك_نداري_ND_اري": "numpydantic.ndarray.NDArray",
    "نومبيدانتيك_نداري_ND_اري_ميتا": "numpydantic.ndarray.NDArrayMeta",
    "نومبيدانتيك_يكسيبتيونس_تو_كثير_مطابقات_خطأ": "numpydantic.exceptions.TooManyMatchesError",
    "نومبيدانتيك_يكسيبتيونس_دتيب_خطأ": "numpydantic.exceptions.DtypeError",
    "نومبيدانتيك_يكسيبتيونس_شاب_خطأ": "numpydantic.exceptions.ShapeError",
    "نومبيدانتيك_يكسيبتيونس_طابق_خطأ": "numpydantic.exceptions.MatchError",
    "نومبيدانتيك_يكسيبتيونس_مارك_ميسماتش_خطأ": "numpydantic.exceptions.MarkMismatchError",
    "نومبيدانتيك_يكسيبتيونس_نو_طابق_خطأ": "numpydantic.exceptions.NoMatchError",
    "نومبيدانتيك_يكسيبتيونس_ينتيرفاك_خطأ": "numpydantic.exceptions.InterfaceError",
    "نومبيدانتيك_ينتيرفاك_تيبينج_كونستروكتور_سبيك": "numpydantic.interface.typing.ConstructorSpec",
    "نومبيدانتيك_ينتيرفاك_تيبينج_ينتيرفاك_تيبينج": "numpydantic.interface.typing.InterfaceTyping",
    "نومبيدانتيك_ينتيرفاك_تيبينج_ينتيرفاك_تيبينج_يميت_كونستروكتور_ساورك": "numpydantic.interface.typing.InterfaceTyping.emit_constructor_source",
    "نومبيدانتيك_ينتيرفاك_تيبينج_ينتيرفاك_تيبينج_يميت_يمبورتس": "numpydantic.interface.typing.InterfaceTyping.emit_imports",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_تيبينج": "numpydantic.interface.dask.DaskTyping",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_تيبينج_يميت_كونستروكتور_ساورك": "numpydantic.interface.dask.DaskTyping.emit_constructor_source",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_تيبينج_يميت_يمبورتس": "numpydantic.interface.dask.DaskTyping.emit_imports",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_جسون_قاموس": "numpydantic.interface.dask.DaskJsonDict",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_جسون_قاموس_إلى_اري_ينبوت": "numpydantic.interface.dask.DaskJsonDict.to_array_input",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك": "numpydantic.interface.dask.DaskInterface",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_إلى_جسون": "numpydantic.interface.dask.DaskInterface.to_json",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_تشيك": "numpydantic.interface.dask.DaskInterface.check",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_جلب_وبجيكت_دتيب": "numpydantic.interface.dask.DaskInterface.get_object_dtype",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_قبل_فاليداتيون": "numpydantic.interface.dask.DaskInterface.before_validation",
    "نومبيدانتيك_ينتيرفاك_داسك_داسك_ينتيرفاك_ينابليد": "numpydantic.interface.dask.DaskInterface.enabled",
    "نومبيدانتيك_ينتيرفاك_زار_زار_اري_مسار": "numpydantic.interface.zarr.ZarrArrayPath",
    "نومبيدانتيك_ينتيرفاك_زار_زار_اري_مسار_افتح": "numpydantic.interface.zarr.ZarrArrayPath.open",
    "نومبيدانتيك_ينتيرفاك_زار_زار_اري_مسار_فروم_يتيرابل": "numpydantic.interface.zarr.ZarrArrayPath.from_iterable",
    "نومبيدانتيك_ينتيرفاك_زار_زار_تيبينج": "numpydantic.interface.zarr.ZarrTyping",
    "نومبيدانتيك_ينتيرفاك_زار_زار_تيبينج_يميت_كونستروكتور_ساورك": "numpydantic.interface.zarr.ZarrTyping.emit_constructor_source",
    "نومبيدانتيك_ينتيرفاك_زار_زار_تيبينج_يميت_يمبورتس": "numpydantic.interface.zarr.ZarrTyping.emit_imports",
    "نومبيدانتيك_ينتيرفاك_زار_زار_جسون_قاموس": "numpydantic.interface.zarr.ZarrJsonDict",
    "نومبيدانتيك_ينتيرفاك_زار_زار_جسون_قاموس_إلى_اري_ينبوت": "numpydantic.interface.zarr.ZarrJsonDict.to_array_input",
    "نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك": "numpydantic.interface.zarr.ZarrInterface",
    "نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_إلى_جسون": "numpydantic.interface.zarr.ZarrInterface.to_json",
    "نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_تشيك": "numpydantic.interface.zarr.ZarrInterface.check",
    "نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_جلب_دتيب": "numpydantic.interface.zarr.ZarrInterface.get_dtype",
    "نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_قبل_فاليداتيون": "numpydantic.interface.zarr.ZarrInterface.before_validation",
    "نومبيدانتيك_ينتيرفاك_زار_زار_ينتيرفاك_ينابليد": "numpydantic.interface.zarr.ZarrInterface.enabled",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_بروكسي": "numpydantic.interface.video.VideoProxy",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_بروكسي_أغلق": "numpydantic.interface.video.VideoProxy.close",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_بروكسي_بروكسي_فور": "numpydantic.interface.video.VideoProxy.proxy_for",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_جسون_قاموس": "numpydantic.interface.video.VideoJsonDict",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_جسون_قاموس_إلى_اري_ينبوت": "numpydantic.interface.video.VideoJsonDict.to_array_input",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك": "numpydantic.interface.video.VideoInterface",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك_إلى_جسون": "numpydantic.interface.video.VideoInterface.to_json",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك_تشيك": "numpydantic.interface.video.VideoInterface.check",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك_قبل_فاليداتيون": "numpydantic.interface.video.VideoInterface.before_validation",
    "نومبيدانتيك_ينتيرفاك_فيديو_فيديو_ينتيرفاك_ينابليد": "numpydantic.interface.video.VideoInterface.enabled",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_تيبينج": "numpydantic.interface.numpy.NumpyTyping",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_تيبينج_يميت_كونستروكتور_ساورك": "numpydantic.interface.numpy.NumpyTyping.emit_constructor_source",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_تيبينج_يميت_يمبورتس": "numpydantic.interface.numpy.NumpyTyping.emit_imports",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_جسون_قاموس": "numpydantic.interface.numpy.NumpyJsonDict",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_جسون_قاموس_إلى_اري_ينبوت": "numpydantic.interface.numpy.NumpyJsonDict.to_array_input",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك": "numpydantic.interface.numpy.NumpyInterface",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك_إلى_جسون": "numpydantic.interface.numpy.NumpyInterface.to_json",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك_تشيك": "numpydantic.interface.numpy.NumpyInterface.check",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك_قبل_فاليداتيون": "numpydantic.interface.numpy.NumpyInterface.before_validation",
    "نومبيدانتيك_ينتيرفاك_نومبي_نومبي_ينتيرفاك_ينابليد": "numpydantic.interface.numpy.NumpyInterface.enabled",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_اري_مسار": "numpydantic.interface.hdf5.H5ArrayPath",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي": "numpydantic.interface.hdf5.H5Proxy",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_أغلق": "numpydantic.interface.hdf5.H5Proxy.close",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_اري_يكسيستس": "numpydantic.interface.hdf5.H5Proxy.array_exists",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_افتح": "numpydantic.interface.hdf5.H5Proxy.open",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_بروكسي_فور": "numpydantic.interface.hdf5.H5Proxy.proxy_for",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_بروكسي_فروم_ه_5_اري": "numpydantic.interface.hdf5.H5Proxy.from_h5array",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_جسون_قاموس": "numpydantic.interface.hdf5.H5JsonDict",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_جسون_قاموس_إلى_اري_ينبوت": "numpydantic.interface.hdf5.H5JsonDict.to_array_input",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك": "numpydantic.interface.hdf5.H5Interface",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_إلى_جسون": "numpydantic.interface.hdf5.H5Interface.to_json",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_تشيك": "numpydantic.interface.hdf5.H5Interface.check",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_جلب_دتيب": "numpydantic.interface.hdf5.H5Interface.get_dtype",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_قبل_فاليداتيون": "numpydantic.interface.hdf5.H5Interface.before_validation",
    "نومبيدانتيك_ينتيرفاك_هدف_5_H_5_ينتيرفاك_ينابليد": "numpydantic.interface.hdf5.H5Interface.enabled",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_بروكسي": "numpydantic.interface.interface.Proxy",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_بروكسي_بروكسي_فور": "numpydantic.interface.interface.Proxy.proxy_for",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس": "numpydantic.interface.interface.JsonDict",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_إلى_اري_ينبوت": "numpydantic.interface.interface.JsonDict.to_array_input",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_ريسولف_بيثون_يدينتيفير": "numpydantic.interface.interface.JsonDict.resolve_python_identifier",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_ريشاب_ينبوت": "numpydantic.interface.interface.JsonDict.reshape_input",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_كاست_وبجيكتس": "numpydantic.interface.interface.JsonDict.cast_objects",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_هاندل_ينبوت": "numpydantic.interface.interface.JsonDict.handle_input",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_جسون_قاموس_هل_فاليد": "numpydantic.interface.interface.JsonDict.is_valid",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ماركيد_جسون": "numpydantic.interface.interface.MarkedJson",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ماركيد_جسون_تري_كاست": "numpydantic.interface.interface.MarkedJson.try_cast",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك": "numpydantic.interface.interface.Interface",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_إلى_جسون": "numpydantic.interface.interface.Interface.to_json",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_بعد_فاليدات_دتيب": "numpydantic.interface.interface.Interface.after_validate_dtype",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_بعد_فاليداتيون": "numpydantic.interface.interface.Interface.after_validation",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_تشيك": "numpydantic.interface.interface.Interface.check",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_جلب_دتيب": "numpydantic.interface.interface.Interface.get_dtype",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_جلب_شاب": "numpydantic.interface.interface.Interface.get_shape",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_جلب_وبجيكت_دتيب": "numpydantic.interface.interface.Interface.get_object_dtype",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ديسيرياليز": "numpydantic.interface.interface.Interface.deserialize",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ريتورن_أنواع": "numpydantic.interface.interface.Interface.return_types",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ريس_فور_دتيب": "numpydantic.interface.interface.Interface.raise_for_dtype",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ريس_فور_شاب": "numpydantic.interface.interface.Interface.raise_for_shape",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_طابق": "numpydantic.interface.interface.Interface.match",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_طابق_اوتبوت": "numpydantic.interface.interface.Interface.match_output",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_طابق_مارك": "numpydantic.interface.interface.Interface.match_mark",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_فاليدات": "numpydantic.interface.interface.Interface.validate",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_فاليدات_دتيب": "numpydantic.interface.interface.Interface.validate_dtype",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_فاليدات_شاب": "numpydantic.interface.interface.Interface.validate_shape",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_قبل_فاليداتيون": "numpydantic.interface.interface.Interface.before_validation",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك": "numpydantic.interface.interface.InterfaceMark",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك_جسون": "numpydantic.interface.interface.Interface.mark_json",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك_طابق_حسب_اسم": "numpydantic.interface.interface.InterfaceMark.match_by_name",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك_هل_فاليد": "numpydantic.interface.interface.InterfaceMark.is_valid",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_مارك_ينتيرفاك": "numpydantic.interface.interface.Interface.mark_interface",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ينابليد": "numpydantic.interface.interface.Interface.enabled",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ينبوت_أنواع": "numpydantic.interface.interface.Interface.input_types",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_ينتيرفاك_ينتيرفاسيس": "numpydantic.interface.interface.Interface.interfaces",
}

NUMPYDANTIC_CONSTS = {
    "نومبيدانتيك_ستشيما_TYPE_تشيكينج": "numpydantic.schema.TYPE_CHECKING",
    "نومبيدانتيك_فيندور_نبتيبينج_ستروكتور_يكسبريسيون_TYPE_تشيكينج": "numpydantic.vendor.nptyping.structure_expression.TYPE_CHECKING",
    "نومبيدانتيك_فيندور_نبتيبينج_شاب_يكسبريسيون_TYPE_تشيكينج": "numpydantic.vendor.nptyping.shape_expression.TYPE_CHECKING",
    "نومبيدانتيك_نداري_TYPE_تشيكينج": "numpydantic.ndarray.TYPE_CHECKING",
    "نومبيدانتيك_ينتيرفاك_نومبي_ينابليد": "numpydantic.interface.numpy.ENABLED",
    "نومبيدانتيك_ينتيرفاك_ينتيرفاك_TYPE_تشيكينج": "numpydantic.interface.interface.TYPE_CHECKING",
}

IMPORT_MODULES = ['numpydantic', 'numpydantic.annotation', 'numpydantic.exceptions', 'numpydantic.interface.dask', 'numpydantic.interface.hdf5', 'numpydantic.interface.interface', 'numpydantic.interface.numpy', 'numpydantic.interface.typing', 'numpydantic.interface.video', 'numpydantic.interface.zarr', 'numpydantic.ndarray', 'numpydantic.schema', 'numpydantic.serialization', 'numpydantic.types', 'numpydantic.validation.dtype', 'numpydantic.validation.shape', 'numpydantic.vendor.nptyping.assert_isinstance', 'numpydantic.vendor.nptyping.base_meta_classes', 'numpydantic.vendor.nptyping.error', 'numpydantic.vendor.nptyping.nptyping_type', 'numpydantic.vendor.nptyping.shape', 'numpydantic.vendor.nptyping.shape_expression', 'numpydantic.vendor.nptyping.structure', 'numpydantic.vendor.nptyping.structure_expression']
IMPORT_CHECK = r"(?<![\w.])(?:numpydantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUMPYDANTIC_HELP = [
    "# numpydantic - مكتبة numpydantic — مكتبة numpydantic للغة APL للغة APL",
]

_NUMPYDANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _numpydantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUMPYDANTIC_CONSTS:
        return NUMPYDANTIC_CONSTS[word]
    if word in NUMPYDANTIC_FUNCS:
        return NUMPYDANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUMPYDANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUMPYDANTIC_TOKEN.sub(_numpydantic_replace, text)
