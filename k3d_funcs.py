"""مولّد تلقائياً — مكتبة k3d لـ APL.

مكتبة k3d للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية k3d، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

K3D_FUNCS = {
    "ك_3_د_بلاتونيك_بلاتونيك_سوليد": "k3d.platonic.PlatonicSolid",
    "ك_3_د_بلاتونيك_تيتراهيدرون": "k3d.platonic.Tetrahedron",
    "ك_3_د_بلاتونيك_دوديكاهيدرون": "k3d.platonic.Dodecahedron",
    "ك_3_د_بلاتونيك_كوب": "k3d.platonic.Cube",
    "ك_3_د_بلاتونيك_وكتاهيدرون": "k3d.platonic.Octahedron",
    "ك_3_د_بلاتونيك_يكوساهيدرون": "k3d.platonic.Icosahedron",
    "ك_3_د_فاكتوري_جيوميتري_أسطر": "k3d.factory.geometry.lines",
    "ك_3_د_فاكتوري_جيوميتري_ستل": "k3d.factory.geometry.stl",
    "ك_3_د_فاكتوري_جيوميتري_سطر": "k3d.factory.geometry.line",
    "ك_3_د_فاكتوري_جيوميتري_سورفاك": "k3d.factory.geometry.surface",
    "ك_3_د_فاكتوري_جيوميتري_ميش": "k3d.factory.geometry.mesh",
    "ك_3_د_فاكتوري_فتك_فتك_بولي_بيانات": "k3d.factory.vtk.vtk_poly_data",
    "ك_3_د_فاكتوري_فولوميتريك_سبارس_فوكسيلس": "k3d.factory.volumetric.sparse_voxels",
    "ك_3_د_فاكتوري_فولوميتريك_فوكسيل_مقطع": "k3d.factory.volumetric.voxel_chunk",
    "ك_3_د_فاكتوري_فولوميتريك_فوكسيلس": "k3d.factory.volumetric.voxels",
    "ك_3_د_فاكتوري_فولوميتريك_فوكسيلس_جمّع": "k3d.factory.volumetric.voxels_group",
    "ك_3_د_فاكتوري_فولوميتريك_فولوم": "k3d.factory.volumetric.volume",
    "ك_3_د_فاكتوري_فولوميتريك_فولوم_شريحة": "k3d.factory.volumetric.volume_slice",
    "ك_3_د_فاكتوري_فولوميتريك_مارتشينج_كوبيس": "k3d.factory.volumetric.marching_cubes",
    "ك_3_د_فاكتوري_فولوميتريك_ميب": "k3d.factory.volumetric.mip",
    "ك_3_د_فاكتوري_كومون_فاكتوري_كولور": "k3d.factory.common.factory_color",
    "ك_3_د_فاليداتيون_ستل_اسي_ستل_بيانات": "k3d.validation.stl.AsciiStlData",
    "ك_3_د_فاليداتيون_ستل_اسي_ستل_بيانات_فاليدات": "k3d.validation.stl.AsciiStlData.validate",
    "ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات": "k3d.validation.stl.BinaryStlData",
    "ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات_فاليدات": "k3d.validation.stl.BinaryStlData.validate",
    "ك_3_د_فاليداتيون_ستل_فيرتيسيس_فروم_اسي": "k3d.validation.stl.vertices_from_ascii",
    "ك_3_د_فاليداتيون_ستل_فيرتيسيس_فروم_بيناري": "k3d.validation.stl.vertices_from_binary",
    "ك_3_د_هيلبيرس_أدنى_باوندينج_ديمينسيون": "k3d.helpers.min_bounding_dimension",
    "ك_3_د_هيلبيرس_إلى_جسون": "k3d.helpers.to_json",
    "ك_3_د_هيلبيرس_اري": "k3d.helpers.Array",
    "ك_3_د_هيلبيرس_اري_إلى_جسون": "k3d.helpers.array_to_json",
    "ك_3_د_هيلبيرس_اري_سيرياليزاتيون_وراب": "k3d.helpers.array_serialization_wrap",
    "ك_3_د_هيلبيرس_اري_فاليدات": "k3d.helpers.Array.validate",
    "ك_3_د_هيلبيرس_باك_كولورس": "k3d.helpers.pack_colors",
    "ك_3_د_هيلبيرس_باوندينج_كورنيرس": "k3d.helpers.bounding_corners",
    "ك_3_د_هيلبيرس_تشيك_اتريبوت_كولور_مدى": "k3d.helpers.check_attribute_color_range",
    "ك_3_د_هيلبيرس_تشيك_ونسيجنيد_مدى": "k3d.helpers.check_unsigned_range",
    "ك_3_د_هيلبيرس_جسون_إلى_اري": "k3d.helpers.json_to_array",
    "ك_3_د_هيلبيرس_جلب_باوندينج_بوكس": "k3d.helpers.get_bounding_box",
    "ك_3_د_هيلبيرس_جلب_باوندينج_بوكس_بوينت": "k3d.helpers.get_bounding_box_point",
    "ك_3_د_هيلبيرس_جلب_باوندينج_بوكس_بوينتس": "k3d.helpers.get_bounding_box_points",
    "ك_3_د_هيلبيرس_دونلود": "k3d.helpers.download",
    "ك_3_د_هيلبيرس_رجب_فولوم_تشانيلس": "k3d.helpers.rgb_volume_channels",
    "ك_3_د_هيلبيرس_رد_نداء_سيرياليزاتيون_وراب": "k3d.helpers.callback_serialization_wrap",
    "ك_3_د_هيلبيرس_سبارس_فوكسيلس_فاليداتيون": "k3d.helpers.sparse_voxels_validation",
    "ك_3_د_هيلبيرس_شاب_فاليداتيون": "k3d.helpers.shape_validation",
    "ك_3_د_هيلبيرس_صحيح": "k3d.helpers.Int",
    "ك_3_د_هيلبيرس_صحيح_فاليدات": "k3d.helpers.Int.validate",
    "ك_3_د_هيلبيرس_طبّق_كولورس": "k3d.helpers.map_colors",
    "ك_3_د_هيلبيرس_عشري": "k3d.helpers.Float",
    "ك_3_د_هيلبيرس_عشري_فاليدات": "k3d.helpers.Float.validate",
    "ك_3_د_هيلبيرس_فروم_جسون": "k3d.helpers.from_json",
    "ك_3_د_هيلبيرس_كواد": "k3d.helpers.quad",
    "ك_3_د_هيلبيرس_كونتاور": "k3d.helpers.contour",
    "ك_3_د_هيلبيرس_مينماكس": "k3d.helpers.minmax",
    "ك_3_د_هيلبيرس_ونيفي_كولور_طبّق": "k3d.helpers.unify_color_map",
    "ك_3_د_هيلبيرس_يماج_فورمات": "k3d.helpers.image_format",
    "ك_3_د_هيلبيرس_ينفيرونمينت_إلى_جسون": "k3d.helpers.environment_to_json",
    "ك_3_د_هيلبيرس_ينفيرونمينت_فروم_جسون": "k3d.helpers.environment_from_json",
    "ك_3_د_وبجيكتس_أساس_جمّع": "k3d.objects.base.Group",
    "ك_3_د_وبجيكتس_أساس_دراوابل": "k3d.objects.base.Drawable",
    "ك_3_د_وبجيكتس_أساس_دراوابل_بوش_بيانات": "k3d.objects.base.Drawable.push_data",
    "ك_3_د_وبجيكتس_أساس_دراوابل_جلب_بيناري": "k3d.objects.base.Drawable.get_binary",
    "ك_3_د_وبجيكتس_أساس_دراوابل_فيتش_بيانات": "k3d.objects.base.Drawable.fetch_data",
    "ك_3_د_وبجيكتس_أساس_دراوابل_كلون": "k3d.objects.base.Drawable.clone",
    "ك_3_د_وبجيكتس_أساس_دراوابل_ويث_رد_نداء": "k3d.objects.base.DrawableWithCallback",
    "ك_3_د_وبجيكتس_أساس_دراوابل_ويث_فوكسيل_رد_نداء": "k3d.objects.base.DrawableWithVoxelCallback",
    "ك_3_د_وبجيكتس_أساس_ريسولف_كولور": "k3d.objects.base.resolve_color",
    "ك_3_د_وبجيكتس_أساس_سينجل_ور_قائمة": "k3d.objects.base.SingleOrList",
    "ك_3_د_وبجيكتس_أساس_فوكسيل_مقطع": "k3d.objects.base.VoxelChunk",
    "ك_3_د_وبجيكتس_أساس_فوكسيل_مقطع_بوش_بيانات": "k3d.objects.base.VoxelChunk.push_data",
    "ك_3_د_وبجيكتس_أساس_فوكسيل_مقطع_جلب_بيناري": "k3d.objects.base.VoxelChunk.get_binary",
    "ك_3_د_وبجيكتس_أساس_قائمة_ور_اري": "k3d.objects.base.ListOrArray",
    "ك_3_د_وبجيكتس_أساس_قائمة_ور_اري_فاليدات": "k3d.objects.base.ListOrArray.validate",
    "ك_3_د_وبجيكتس_أساس_قائمة_ور_اري_فاليدات_يليمينتس": "k3d.objects.base.ListOrArray.validate_elements",
    "ك_3_د_وبجيكتس_أساس_قائمة_ور_سينجل": "k3d.objects.base.ListOrSingle",
    "ك_3_د_وبجيكتس_أساس_كلون_وبجيكت": "k3d.objects.base.clone_object",
    "ك_3_د_وبجيكتس_أساس_وقت_سيريس": "k3d.objects.base.TimeSeries",
    "ك_3_د_وبجيكتس_أساس_وقت_سيريس_افتراضي": "k3d.objects.base.TimeSeries.default",
    "ك_3_د_وبجيكتس_أساس_يملك_بيانات": "k3d.objects.base.has_data",
    "ك_3_د_وبجيكتس_بوينتس_بوينتس": "k3d.objects.points.Points",
    "ك_3_د_وبجيكتس_بوينتس_بوينتس_جلب_باوندينج_بوكس": "k3d.objects.points.Points.get_bounding_box",
    "ك_3_د_وبجيكتس_تيكستور_تيكستور": "k3d.objects.texture.Texture",
    "ك_3_د_وبجيكتس_تيكستور_تيكستور_جلب_باوندينج_بوكس": "k3d.objects.texture.Texture.get_bounding_box",
    "ك_3_د_وبجيكتس_جيوميتري_STL": "k3d.objects.geometry.STL",
    "ك_3_د_وبجيكتس_جيوميتري_STL_جلب_باوندينج_بوكس": "k3d.objects.geometry.STL.get_bounding_box",
    "ك_3_د_وبجيكتس_جيوميتري_أسطر": "k3d.objects.geometry.Lines",
    "ك_3_د_وبجيكتس_جيوميتري_أسطر_جلب_باوندينج_بوكس": "k3d.objects.geometry.Lines.get_bounding_box",
    "ك_3_د_وبجيكتس_جيوميتري_سطر": "k3d.objects.geometry.Line",
    "ك_3_د_وبجيكتس_جيوميتري_سطر_جلب_باوندينج_بوكس": "k3d.objects.geometry.Line.get_bounding_box",
    "ك_3_د_وبجيكتس_جيوميتري_سورفاك": "k3d.objects.geometry.Surface",
    "ك_3_د_وبجيكتس_جيوميتري_سورفاك_جلب_باوندينج_بوكس": "k3d.objects.geometry.Surface.get_bounding_box",
    "ك_3_د_وبجيكتس_جيوميتري_ميش": "k3d.objects.geometry.Mesh",
    "ك_3_د_وبجيكتس_جيوميتري_ميش_جلب_باوندينج_بوكس": "k3d.objects.geometry.Mesh.get_bounding_box",
    "ك_3_د_وبجيكتس_فولوميتريك_MIP": "k3d.objects.volumetric.MIP",
    "ك_3_د_وبجيكتس_فولوميتريك_MIP_جلب_باوندينج_بوكس": "k3d.objects.volumetric.MIP.get_bounding_box",
    "ك_3_د_وبجيكتس_فولوميتريك_سبارس_فوكسيلس": "k3d.objects.volumetric.SparseVoxels",
    "ك_3_د_وبجيكتس_فولوميتريك_سبارس_فوكسيلس_جلب_باوندينج_بوكس": "k3d.objects.volumetric.SparseVoxels.get_bounding_box",
    "ك_3_د_وبجيكتس_فولوميتريك_فوكسيلس": "k3d.objects.volumetric.Voxels",
    "ك_3_د_وبجيكتس_فولوميتريك_فوكسيلس_جلب_باوندينج_بوكس": "k3d.objects.volumetric.Voxels.get_bounding_box",
    "ك_3_د_وبجيكتس_فولوميتريك_فوكسيلس_جمّع": "k3d.objects.volumetric.VoxelsGroup",
    "ك_3_د_وبجيكتس_فولوميتريك_فوكسيلس_جمّع_جلب_باوندينج_بوكس": "k3d.objects.volumetric.VoxelsGroup.get_bounding_box",
    "ك_3_د_وبجيكتس_فولوميتريك_فولوم": "k3d.objects.volumetric.Volume",
    "ك_3_د_وبجيكتس_فولوميتريك_فولوم_جلب_باوندينج_بوكس": "k3d.objects.volumetric.Volume.get_bounding_box",
    "ك_3_د_وبجيكتس_فولوميتريك_فولوم_شادو_طبّق_حدّث": "k3d.objects.volumetric.Volume.shadow_map_update",
    "ك_3_د_وبجيكتس_فولوميتريك_فولوم_شريحة": "k3d.objects.volumetric.VolumeSlice",
    "ك_3_د_وبجيكتس_فولوميتريك_فولوم_شريحة_جلب_باوندينج_بوكس": "k3d.objects.volumetric.VolumeSlice.get_bounding_box",
    "ك_3_د_وبجيكتس_فولوميتريك_مارتشينج_كوبيس": "k3d.objects.volumetric.MarchingCubes",
    "ك_3_د_وبجيكتس_فولوميتريك_مارتشينج_كوبيس_جلب_باوندينج_بوكس": "k3d.objects.volumetric.MarchingCubes.get_bounding_box",
    "ك_3_د_وبجيكتس_فيكتورس_فيكتور_فيلد": "k3d.objects.vectors.VectorField",
    "ك_3_د_وبجيكتس_فيكتورس_فيكتور_فيلد_جلب_باوندينج_بوكس": "k3d.objects.vectors.VectorField.get_bounding_box",
    "ك_3_د_وبجيكتس_فيكتورس_فيكتورس": "k3d.objects.vectors.Vectors",
    "ك_3_د_وبجيكتس_فيكتورس_فيكتورس_جلب_باوندينج_بوكس": "k3d.objects.vectors.Vectors.get_bounding_box",
    "ك_3_د_وبجيكتس_نص_تيكستور_نص": "k3d.objects.text.TextureText",
    "ك_3_د_وبجيكتس_نص_تيكستور_نص_جلب_باوندينج_بوكس": "k3d.objects.text.TextureText.get_bounding_box",
    "ك_3_د_وبجيكتس_نص_لابيل": "k3d.objects.text.Label",
    "ك_3_د_وبجيكتس_نص_لابيل_جلب_باوندينج_بوكس": "k3d.objects.text.Label.get_bounding_box",
    "ك_3_د_وبجيكتس_نص_نص": "k3d.objects.text.Text",
    "ك_3_د_وبجيكتس_نص_نص_2_د": "k3d.objects.text.Text2d",
    "ك_3_د_وبجيكتس_نص_نص_2_د_جلب_باوندينج_بوكس": "k3d.objects.text.Text2d.get_bounding_box",
    "ك_3_د_وبجيكتس_نص_نص_جلب_باوندينج_بوكس": "k3d.objects.text.Text.get_bounding_box",
    "ك_3_د_وبجيكتس_وتيلس_إنشاء_وبجيكت": "k3d.objects.utils.create_object",
    "ك_3_د_ينفيرونمينتس_افيلابل": "k3d.environments.available",
    "ك_3_د_ينفيرونمينتس_حمّل": "k3d.environments.load",
    "ك_3_د_ينفيرونمينتس_ساف_جس": "k3d.environments.save_js",
}

K3D_CONSTS = {
    "ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات_COUNT_SIZE": "k3d.validation.stl.BinaryStlData.COUNT_SIZE",
    "ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات_FACET_SIZE": "k3d.validation.stl.BinaryStlData.FACET_SIZE",
    "ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات_هيدير": "k3d.validation.stl.BinaryStlData.HEADER",
    "ك_3_د_وبجيكتس_أساس_شينينيس_ريموفيد": "k3d.objects.base.SHININESS_REMOVED",
    "ك_3_د_وبجيكتس_أساس_نيوترال_COLOR": "k3d.objects.base.NEUTRAL_COLOR",
}

IMPORT_MODULES = ['k3d', 'k3d.environments', 'k3d.factory.common', 'k3d.factory.geometry', 'k3d.factory.gltf', 'k3d.factory.plot', 'k3d.factory.points', 'k3d.factory.text', 'k3d.factory.texture', 'k3d.factory.vectors', 'k3d.factory.volumetric', 'k3d.factory.vtk', 'k3d.helpers', 'k3d.objects.base', 'k3d.objects.geometry', 'k3d.objects.points', 'k3d.objects.text', 'k3d.objects.texture', 'k3d.objects.utils', 'k3d.objects.vectors', 'k3d.objects.volumetric', 'k3d.platonic', 'k3d.plot', 'k3d.plot.plot_base', 'k3d.plot.plot_camera', 'k3d.plot.plot_display', 'k3d.plot.plot_objects', 'k3d.plot.plot_serialization', 'k3d.plot.plot_snapshot', 'k3d.plot.plot_time', 'k3d.transfer_function_editor', 'k3d.transform', 'k3d.validation.stl']
IMPORT_CHECK = r"(?<![\w.])(?:k3d)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

K3D_HELP = [
    "# k3d - مكتبة k3d للغة APL",
]

_K3D_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _k3d_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in K3D_CONSTS:
        return K3D_CONSTS[word]
    if word in K3D_FUNCS:
        return K3D_FUNCS[word] + (open_paren or "")
    return match.group(0)


def K3D_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _K3D_TOKEN.sub(_k3d_replace, text)
