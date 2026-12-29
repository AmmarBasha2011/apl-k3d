Last updated: 2026-12-14

# مكتبة k3d للغة APL

مكتبة k3d للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `k3d`.

## التثبيت

```
عمار مكتبة تحميل k3d
```

أو من داخل مشروعك:

```apl
استورد k3d
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `k3d`، فلازم تكون متسطبة:

```
pip install k3d
```

## الكلمات اللي بتضيفها

**130 عنصراً عربياً** (الدوال: 125، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ك_3_د_بلاتونيك_بلاتونيك_سوليد` | `k3d.platonic.PlatonicSolid` | دالة |
| `ك_3_د_بلاتونيك_تيتراهيدرون` | `k3d.platonic.Tetrahedron` | دالة |
| `ك_3_د_بلاتونيك_دوديكاهيدرون` | `k3d.platonic.Dodecahedron` | دالة |
| `ك_3_د_بلاتونيك_كوب` | `k3d.platonic.Cube` | دالة |
| `ك_3_د_بلاتونيك_وكتاهيدرون` | `k3d.platonic.Octahedron` | دالة |
| `ك_3_د_بلاتونيك_يكوساهيدرون` | `k3d.platonic.Icosahedron` | دالة |
| `ك_3_د_فاكتوري_جيوميتري_أسطر` | `k3d.factory.geometry.lines` | دالة |
| `ك_3_د_فاكتوري_جيوميتري_ستل` | `k3d.factory.geometry.stl` | دالة |
| `ك_3_د_فاكتوري_جيوميتري_سطر` | `k3d.factory.geometry.line` | دالة |
| `ك_3_د_فاكتوري_جيوميتري_سورفاك` | `k3d.factory.geometry.surface` | دالة |
| `ك_3_د_فاكتوري_جيوميتري_ميش` | `k3d.factory.geometry.mesh` | دالة |
| `ك_3_د_فاكتوري_فتك_فتك_بولي_بيانات` | `k3d.factory.vtk.vtk_poly_data` | دالة |
| `ك_3_د_فاكتوري_فولوميتريك_سبارس_فوكسيلس` | `k3d.factory.volumetric.sparse_voxels` | دالة |
| `ك_3_د_فاكتوري_فولوميتريك_فوكسيل_مقطع` | `k3d.factory.volumetric.voxel_chunk` | دالة |
| `ك_3_د_فاكتوري_فولوميتريك_فوكسيلس` | `k3d.factory.volumetric.voxels` | دالة |
| `ك_3_د_فاكتوري_فولوميتريك_فوكسيلس_جمّع` | `k3d.factory.volumetric.voxels_group` | دالة |
| `ك_3_د_فاكتوري_فولوميتريك_فولوم` | `k3d.factory.volumetric.volume` | دالة |
| `ك_3_د_فاكتوري_فولوميتريك_فولوم_شريحة` | `k3d.factory.volumetric.volume_slice` | دالة |
| `ك_3_د_فاكتوري_فولوميتريك_مارتشينج_كوبيس` | `k3d.factory.volumetric.marching_cubes` | دالة |
| `ك_3_د_فاكتوري_فولوميتريك_ميب` | `k3d.factory.volumetric.mip` | دالة |
| `ك_3_د_فاكتوري_كومون_فاكتوري_كولور` | `k3d.factory.common.factory_color` | دالة |
| `ك_3_د_فاليداتيون_ستل_اسي_ستل_بيانات` | `k3d.validation.stl.AsciiStlData` | دالة |
| `ك_3_د_فاليداتيون_ستل_اسي_ستل_بيانات_فاليدات` | `k3d.validation.stl.AsciiStlData.validate` | دالة |
| `ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات` | `k3d.validation.stl.BinaryStlData` | دالة |
| `ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات_فاليدات` | `k3d.validation.stl.BinaryStlData.validate` | دالة |
| `ك_3_د_فاليداتيون_ستل_فيرتيسيس_فروم_اسي` | `k3d.validation.stl.vertices_from_ascii` | دالة |
| `ك_3_د_فاليداتيون_ستل_فيرتيسيس_فروم_بيناري` | `k3d.validation.stl.vertices_from_binary` | دالة |
| `ك_3_د_هيلبيرس_أدنى_باوندينج_ديمينسيون` | `k3d.helpers.min_bounding_dimension` | دالة |
| `ك_3_د_هيلبيرس_إلى_جسون` | `k3d.helpers.to_json` | دالة |
| `ك_3_د_هيلبيرس_اري` | `k3d.helpers.Array` | دالة |
| `ك_3_د_هيلبيرس_اري_إلى_جسون` | `k3d.helpers.array_to_json` | دالة |
| `ك_3_د_هيلبيرس_اري_سيرياليزاتيون_وراب` | `k3d.helpers.array_serialization_wrap` | دالة |
| `ك_3_د_هيلبيرس_اري_فاليدات` | `k3d.helpers.Array.validate` | دالة |
| `ك_3_د_هيلبيرس_باك_كولورس` | `k3d.helpers.pack_colors` | دالة |
| `ك_3_د_هيلبيرس_باوندينج_كورنيرس` | `k3d.helpers.bounding_corners` | دالة |
| `ك_3_د_هيلبيرس_تشيك_اتريبوت_كولور_مدى` | `k3d.helpers.check_attribute_color_range` | دالة |
| `ك_3_د_هيلبيرس_تشيك_ونسيجنيد_مدى` | `k3d.helpers.check_unsigned_range` | دالة |
| `ك_3_د_هيلبيرس_جسون_إلى_اري` | `k3d.helpers.json_to_array` | دالة |
| `ك_3_د_هيلبيرس_جلب_باوندينج_بوكس` | `k3d.helpers.get_bounding_box` | دالة |
| `ك_3_د_هيلبيرس_جلب_باوندينج_بوكس_بوينت` | `k3d.helpers.get_bounding_box_point` | دالة |
| `ك_3_د_هيلبيرس_جلب_باوندينج_بوكس_بوينتس` | `k3d.helpers.get_bounding_box_points` | دالة |
| `ك_3_د_هيلبيرس_دونلود` | `k3d.helpers.download` | دالة |
| `ك_3_د_هيلبيرس_رجب_فولوم_تشانيلس` | `k3d.helpers.rgb_volume_channels` | دالة |
| `ك_3_د_هيلبيرس_رد_نداء_سيرياليزاتيون_وراب` | `k3d.helpers.callback_serialization_wrap` | دالة |
| `ك_3_د_هيلبيرس_سبارس_فوكسيلس_فاليداتيون` | `k3d.helpers.sparse_voxels_validation` | دالة |
| `ك_3_د_هيلبيرس_شاب_فاليداتيون` | `k3d.helpers.shape_validation` | دالة |
| `ك_3_د_هيلبيرس_صحيح` | `k3d.helpers.Int` | دالة |
| `ك_3_د_هيلبيرس_صحيح_فاليدات` | `k3d.helpers.Int.validate` | دالة |
| `ك_3_د_هيلبيرس_طبّق_كولورس` | `k3d.helpers.map_colors` | دالة |
| `ك_3_د_هيلبيرس_عشري` | `k3d.helpers.Float` | دالة |
| `ك_3_د_هيلبيرس_عشري_فاليدات` | `k3d.helpers.Float.validate` | دالة |
| `ك_3_د_هيلبيرس_فروم_جسون` | `k3d.helpers.from_json` | دالة |
| `ك_3_د_هيلبيرس_كواد` | `k3d.helpers.quad` | دالة |
| `ك_3_د_هيلبيرس_كونتاور` | `k3d.helpers.contour` | دالة |
| `ك_3_د_هيلبيرس_مينماكس` | `k3d.helpers.minmax` | دالة |
| `ك_3_د_هيلبيرس_ونيفي_كولور_طبّق` | `k3d.helpers.unify_color_map` | دالة |
| `ك_3_د_هيلبيرس_يماج_فورمات` | `k3d.helpers.image_format` | دالة |
| `ك_3_د_هيلبيرس_ينفيرونمينت_إلى_جسون` | `k3d.helpers.environment_to_json` | دالة |
| `ك_3_د_هيلبيرس_ينفيرونمينت_فروم_جسون` | `k3d.helpers.environment_from_json` | دالة |
| `ك_3_د_وبجيكتس_أساس_جمّع` | `k3d.objects.base.Group` | دالة |
| `ك_3_د_وبجيكتس_أساس_دراوابل` | `k3d.objects.base.Drawable` | دالة |
| `ك_3_د_وبجيكتس_أساس_دراوابل_بوش_بيانات` | `k3d.objects.base.Drawable.push_data` | دالة |
| `ك_3_د_وبجيكتس_أساس_دراوابل_جلب_بيناري` | `k3d.objects.base.Drawable.get_binary` | دالة |
| `ك_3_د_وبجيكتس_أساس_دراوابل_فيتش_بيانات` | `k3d.objects.base.Drawable.fetch_data` | دالة |
| `ك_3_د_وبجيكتس_أساس_دراوابل_كلون` | `k3d.objects.base.Drawable.clone` | دالة |
| `ك_3_د_وبجيكتس_أساس_دراوابل_ويث_رد_نداء` | `k3d.objects.base.DrawableWithCallback` | دالة |
| `ك_3_د_وبجيكتس_أساس_دراوابل_ويث_فوكسيل_رد_نداء` | `k3d.objects.base.DrawableWithVoxelCallback` | دالة |
| `ك_3_د_وبجيكتس_أساس_ريسولف_كولور` | `k3d.objects.base.resolve_color` | دالة |
| `ك_3_د_وبجيكتس_أساس_سينجل_ور_قائمة` | `k3d.objects.base.SingleOrList` | دالة |
| `ك_3_د_وبجيكتس_أساس_فوكسيل_مقطع` | `k3d.objects.base.VoxelChunk` | دالة |
| `ك_3_د_وبجيكتس_أساس_فوكسيل_مقطع_بوش_بيانات` | `k3d.objects.base.VoxelChunk.push_data` | دالة |
| `ك_3_د_وبجيكتس_أساس_فوكسيل_مقطع_جلب_بيناري` | `k3d.objects.base.VoxelChunk.get_binary` | دالة |
| `ك_3_د_وبجيكتس_أساس_قائمة_ور_اري` | `k3d.objects.base.ListOrArray` | دالة |
| `ك_3_د_وبجيكتس_أساس_قائمة_ور_اري_فاليدات` | `k3d.objects.base.ListOrArray.validate` | دالة |
| `ك_3_د_وبجيكتس_أساس_قائمة_ور_اري_فاليدات_يليمينتس` | `k3d.objects.base.ListOrArray.validate_elements` | دالة |
| `ك_3_د_وبجيكتس_أساس_قائمة_ور_سينجل` | `k3d.objects.base.ListOrSingle` | دالة |
| `ك_3_د_وبجيكتس_أساس_كلون_وبجيكت` | `k3d.objects.base.clone_object` | دالة |
| `ك_3_د_وبجيكتس_أساس_وقت_سيريس` | `k3d.objects.base.TimeSeries` | دالة |
| `ك_3_د_وبجيكتس_أساس_وقت_سيريس_افتراضي` | `k3d.objects.base.TimeSeries.default` | دالة |
| `ك_3_د_وبجيكتس_أساس_يملك_بيانات` | `k3d.objects.base.has_data` | دالة |
| `ك_3_د_وبجيكتس_بوينتس_بوينتس` | `k3d.objects.points.Points` | دالة |
| `ك_3_د_وبجيكتس_بوينتس_بوينتس_جلب_باوندينج_بوكس` | `k3d.objects.points.Points.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_تيكستور_تيكستور` | `k3d.objects.texture.Texture` | دالة |
| `ك_3_د_وبجيكتس_تيكستور_تيكستور_جلب_باوندينج_بوكس` | `k3d.objects.texture.Texture.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_STL` | `k3d.objects.geometry.STL` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_STL_جلب_باوندينج_بوكس` | `k3d.objects.geometry.STL.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_أسطر` | `k3d.objects.geometry.Lines` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_أسطر_جلب_باوندينج_بوكس` | `k3d.objects.geometry.Lines.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_سطر` | `k3d.objects.geometry.Line` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_سطر_جلب_باوندينج_بوكس` | `k3d.objects.geometry.Line.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_سورفاك` | `k3d.objects.geometry.Surface` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_سورفاك_جلب_باوندينج_بوكس` | `k3d.objects.geometry.Surface.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_ميش` | `k3d.objects.geometry.Mesh` | دالة |
| `ك_3_د_وبجيكتس_جيوميتري_ميش_جلب_باوندينج_بوكس` | `k3d.objects.geometry.Mesh.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_MIP` | `k3d.objects.volumetric.MIP` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_MIP_جلب_باوندينج_بوكس` | `k3d.objects.volumetric.MIP.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_سبارس_فوكسيلس` | `k3d.objects.volumetric.SparseVoxels` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_سبارس_فوكسيلس_جلب_باوندينج_بوكس` | `k3d.objects.volumetric.SparseVoxels.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فوكسيلس` | `k3d.objects.volumetric.Voxels` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فوكسيلس_جلب_باوندينج_بوكس` | `k3d.objects.volumetric.Voxels.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فوكسيلس_جمّع` | `k3d.objects.volumetric.VoxelsGroup` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فوكسيلس_جمّع_جلب_باوندينج_بوكس` | `k3d.objects.volumetric.VoxelsGroup.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فولوم` | `k3d.objects.volumetric.Volume` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فولوم_جلب_باوندينج_بوكس` | `k3d.objects.volumetric.Volume.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فولوم_شادو_طبّق_حدّث` | `k3d.objects.volumetric.Volume.shadow_map_update` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فولوم_شريحة` | `k3d.objects.volumetric.VolumeSlice` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_فولوم_شريحة_جلب_باوندينج_بوكس` | `k3d.objects.volumetric.VolumeSlice.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_مارتشينج_كوبيس` | `k3d.objects.volumetric.MarchingCubes` | دالة |
| `ك_3_د_وبجيكتس_فولوميتريك_مارتشينج_كوبيس_جلب_باوندينج_بوكس` | `k3d.objects.volumetric.MarchingCubes.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فيكتورس_فيكتور_فيلد` | `k3d.objects.vectors.VectorField` | دالة |
| `ك_3_د_وبجيكتس_فيكتورس_فيكتور_فيلد_جلب_باوندينج_بوكس` | `k3d.objects.vectors.VectorField.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_فيكتورس_فيكتورس` | `k3d.objects.vectors.Vectors` | دالة |
| `ك_3_د_وبجيكتس_فيكتورس_فيكتورس_جلب_باوندينج_بوكس` | `k3d.objects.vectors.Vectors.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_نص_تيكستور_نص` | `k3d.objects.text.TextureText` | دالة |
| `ك_3_د_وبجيكتس_نص_تيكستور_نص_جلب_باوندينج_بوكس` | `k3d.objects.text.TextureText.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_نص_لابيل` | `k3d.objects.text.Label` | دالة |
| `ك_3_د_وبجيكتس_نص_لابيل_جلب_باوندينج_بوكس` | `k3d.objects.text.Label.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_نص_نص` | `k3d.objects.text.Text` | دالة |
| `ك_3_د_وبجيكتس_نص_نص_2_د` | `k3d.objects.text.Text2d` | دالة |
| `ك_3_د_وبجيكتس_نص_نص_2_د_جلب_باوندينج_بوكس` | `k3d.objects.text.Text2d.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_نص_نص_جلب_باوندينج_بوكس` | `k3d.objects.text.Text.get_bounding_box` | دالة |
| `ك_3_د_وبجيكتس_وتيلس_إنشاء_وبجيكت` | `k3d.objects.utils.create_object` | دالة |
| `ك_3_د_ينفيرونمينتس_افيلابل` | `k3d.environments.available` | دالة |
| `ك_3_د_ينفيرونمينتس_حمّل` | `k3d.environments.load` | دالة |
| `ك_3_د_ينفيرونمينتس_ساف_جس` | `k3d.environments.save_js` | دالة |
| `ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات_COUNT_SIZE` | `k3d.validation.stl.BinaryStlData.COUNT_SIZE` | ثابت |
| `ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات_FACET_SIZE` | `k3d.validation.stl.BinaryStlData.FACET_SIZE` | ثابت |
| `ك_3_د_فاليداتيون_ستل_بيناري_ستل_بيانات_هيدير` | `k3d.validation.stl.BinaryStlData.HEADER` | ثابت |
| `ك_3_د_وبجيكتس_أساس_شينينيس_ريموفيد` | `k3d.objects.base.SHININESS_REMOVED` | ثابت |
| `ك_3_د_وبجيكتس_أساس_نيوترال_COLOR` | `k3d.objects.base.NEUTRAL_COLOR` | ثابت |
