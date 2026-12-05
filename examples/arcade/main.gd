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

var player: Vector2 = Vector2(80, 250)
var vy: float = 0
var landed: bool = false
func _physics_process(delta: float) -> void:
    tick += 1
    player.x += 100 * delta
    if tick == 12: vy = -260
    vy += 700 * delta
    player.y += vy * delta
    if player.y >= 250:
        player.y = 250;vy = 0
        if tick > 20: landed = true
    label.text = "ARCADE FIXTURE | jump / land | tick %d" % tick
    queue_redraw()
    if tick == 20: snap("before.png")
    if tick == 66: snap("after.png")
    if tick == 90:
        if not landed or player.y != 250:
            push_error("Arcade landing failed");get_tree().quit(1)
        else:
            print("GDS_FIXTURE_PASS arcade: fixed-step jump and landing")
            get_tree().quit()
func _draw() -> void:
    draw_rect(Rect2(20, 276, 600, 16), Color("52627b"))
    draw_rect(Rect2(player.x - 16, player.y - 24, 32, 48), Color("4edada"))
    draw_circle(Vector2(480, 250), 12, Color("f7b955"))
