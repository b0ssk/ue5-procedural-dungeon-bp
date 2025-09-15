
import unreal

ASSET_ROOT = "/Game/Dungeon"
TYPES_P = f"{ASSET_ROOT}/Types"
BPS_P   = f"{ASSET_ROOT}/Blueprints"
WID_P   = f"{ASSET_ROOT}/Widgets"
MAT_P   = f"{ASSET_ROOT}/Materials"
MAP_P   = f"{ASSET_ROOT}/Maps"

def ensure_folders():
    for p in [ASSET_ROOT, TYPES_P, BPS_P, WID_P, MAT_P, MAP_P]:
        unreal.EditorAssetLibrary.make_directory(p)

def make_material(name, color):
    mat_factory = unreal.MaterialFactoryNew()
    path = f"{MAT_P}/{name}"
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        return unreal.EditorAssetLibrary.load_asset(path)
    m = unreal.AssetToolsHelpers.get_asset_tools().create_asset(name, MAT_P, unreal.Material, mat_factory)
    # Simple: BaseColor = VectorParameter
    ed = unreal.MaterialEditingLibrary
    vec = ed.create_material_expression(m, unreal.MaterialExpressionVectorParameter, -200, 0)
    vec.parameter_name = "BaseColor"
    vec.default_value = color
    ed.connect_material_property(vec, "RGB", unreal.MaterialProperty.MP_BASE_COLOR)
    ed.recompile_material(m)
    return m

def make_enum(name, names):
    enum_factory = unreal.UserDefinedEnumFactoryNew()
    path = f"{TYPES_P}/{name}"
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        return unreal.EditorAssetLibrary.load_asset(path)
    enum = unreal.AssetToolsHelpers.get_asset_tools().create_asset(name, TYPES_P, unreal.UserDefinedEnum, enum_factory)
    for n in names:
        unreal.KismetEditorUtilities.add_enumerator_to_user_defined_enum(enum, n)
    enum.mark_package_dirty()
    return enum

def make_struct(name, fields):
    st_factory = unreal.UserDefinedStructFactory()
    path = f"{TYPES_P}/{name}"
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        return unreal.EditorAssetLibrary.load_asset(path)
    st = unreal.AssetToolsHelpers.get_asset_tools().create_asset(name, TYPES_P, unreal.UserDefinedStruct, st_factory)
    for (fname, ftype) in fields:
        unreal.KismetEditorUtilities.add_member_variable_to_user_defined_struct(st, fname, ftype)
    st.mark_package_dirty()
    return st

def make_actor_bp(name):
    bp_path = f"{BPS_P}/{name}"
    if unreal.EditorAssetLibrary.does_asset_exist(bp_path):
        return unreal.EditorAssetLibrary.load_asset(bp_path)
    bp = unreal.AssetToolsHelpers.get_asset_tools().create_asset(name, BPS_P, unreal.Blueprint, unreal.BlueprintFactory())
    parent = unreal.Actor
    unreal.KismetEditorUtilities.rename_asset(bp, name)
    unreal.BlueprintEditorLibrary.set_parent_class(bp, parent)
    comps = ["FloorISM", "CorridorISM", "WallISM", "DoorFrameISM"]
    sm_cube = unreal.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Cube.Cube")
    for c in comps:
        added = unreal.BlueprintEditorLibrary.add_component(bp, "InstancedStaticMeshComponent", c)
        if sm_cube:
            unreal.BlueprintEditorLibrary.set_editor_property(added, "static_mesh", sm_cube)
    # Exposed variables
    def add_var(vn, vt, default=None):
        unreal.BlueprintEditorLibrary.add_member_variable(bp, vn, vt)
        if default is not None:
            unreal.BlueprintEditorLibrary.set_variable_default_value(bp, vn, str(default))
    add_var("TileWorldSize", unreal.FloatProperty, 400.0)
    add_var("GridWidthTiles", unreal.IntProperty, 80)
    add_var("GridHeightTiles", unreal.IntProperty, 80)
    add_var("RoomCount", unreal.IntProperty, 12)
    add_var("MinRoomSizeTiles", unreal.IntProperty, 4)
    add_var("MaxRoomSizeTiles", unreal.IntProperty, 10)
    add_var("CorridorWidthTiles", unreal.IntProperty, 1)
    add_var("Seed", unreal.IntProperty, 12345)
    add_var("SpawnOnBeginPlay", unreal.BoolProperty, True)
    add_var("DebugDraw", unreal.BoolProperty, False)
    # Runtime placeholders (types to be set in editor if needed)
    add_var("RandomStream", unreal.StructProperty)
    add_var("Rooms", unreal.ArrayProperty)
    add_var("Edges", unreal.ArrayProperty)
    add_var("Occupancy", unreal.ArrayProperty)
    bp.mark_package_dirty()
    unreal.KismetEditorUtilities.compile_blueprint(bp)
    return bp

def make_widget_bp(name):
    w_path = f"{WID_P}/{name}"
    if unreal.EditorAssetLibrary.does_asset_exist(w_path):
        return unreal.EditorAssetLibrary.load_asset(w_path)
    wb = unreal.AssetToolsHelpers.get_asset_tools().create_asset(name, WID_P, unreal.WidgetBlueprint, unreal.WidgetBlueprintFactory())
    wb.mark_package_dirty()
    unreal.KismetEditorUtilities.compile_blueprint(wb)
    return wb

def make_demo_map():
    world = unreal.EditorLevelLibrary.new_level(f"{MAP_P}/Demo_Dungeon")
    return world

def run():
    ensure_folders()
    make_material("M_Floor", unreal.LinearColor(0.23, 0.61, 1.0, 1.0))
    make_material("M_Corridor", unreal.LinearColor(0.18, 0.8, 0.44, 1.0))
    make_material("M_Wall", unreal.LinearColor(0.66, 0.66, 0.66, 1.0))
    make_material("M_Door", unreal.LinearColor(1.0, 0.7, 0.19, 1.0))
    make_enum("ECardinal", ["North", "East", "South", "West"])
    make_struct("SGridPos", [("X", unreal.IntProperty), ("Y", unreal.IntProperty)])
    make_struct("SDoor", [("RoomId", unreal.IntProperty)])
    make_struct("SRoom", [("Id", unreal.IntProperty)])
    make_struct("SEdge", [("FromRoomId", unreal.IntProperty)])
    make_actor_bp("BP_DungeonManager")
    make_widget_bp("WBP_DungeonSettings")
    make_demo_map()
    unreal.SystemLibrary.print_string(None, "Dungeon assets scaffolded. Finish struct fields & wire graphs per Docs/FunctionNodeMaps.md.", text_color=unreal.LinearColor(1,1,0,1))

if __name__ == "__main__":
    run()
