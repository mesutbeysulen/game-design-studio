extends Node2D
var tick: int = 0
var capture: bool = false
var out_dir: String = "res://evidence"
var label: Label
func _ready() -> void:
    capture = "--capture" in OS.get_cmdline_user_args()
    if capture: DirAccess.make_dir_recursive_absolute(out_dir)
    label = Label.new()
    label.position = Vector2(24, 20)
    label.add_theme_font_size_override("font_size", 20)
    add_child(label)
    RenderingServer.set_default_clear_color(Color("18202e"))
func snap(filename: String) -> void:
    if not capture: return
    await RenderingServer.frame_post_draw
    var result := get_viewport().get_texture().get_image().save_png(out_dir + "/" + filename)
    if result != OK:
        push_error("Capture failed")
        get_tree().quit(2)

var server_hp: int = 100
var client_a_seen: Dictionary = {}
var client_b_seen: Dictionary = {}
var a_cues: int = 0
var b_cues: int = 0
func present(id: String, seen: Dictionary) -> bool:
    if seen.has(id): return false
    seen[id] = true
    return true
func _physics_process(_delta: float) -> void:
    tick += 1
    if tick == 40:
        server_hp -= 10
        for duplicate in range(2):
            if present("epoch1:tick40:hit1", client_a_seen): a_cues += 1
            if present("epoch1:tick40:hit1", client_b_seen): b_cues += 1
    label.text = "FIGHTER FIXTURE | server HP %d | cues %d/%d" % [server_hp, a_cues, b_cues]
    queue_redraw()
    if tick == 20: snap("before.png")
    if tick == 46: snap("after.png")
    if tick == 90:
        if server_hp != 90 or a_cues != 1 or b_cues != 1:
            push_error("Fighter authority/dedup failed"); get_tree().quit(1)
        else:
            print("GDS_FIXTURE_PASS fighter: authoritative HP and two presentation consumers; no network transport tested")
            get_tree().quit()
func _draw() -> void:
    draw_rect(Rect2(40, 280, 560, 12), Color("52627b"))
    draw_circle(Vector2(220, 240), 25, Color("4edada"))
    draw_circle(Vector2(390, 240), 25, Color("f7b955"))
    if tick >= 38 and tick <= 50:
        draw_line(Vector2(245, 240), Vector2(370, 240), Color.WHITE, 5)
        draw_arc(Vector2(390, 240), 38, -1, 1, 12, Color("f7b955"), 4)
