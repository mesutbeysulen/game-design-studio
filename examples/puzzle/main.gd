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

var board: Array[int] = [1, 1, 1, 2, 3, 2, 3, 2, 3]
var score: int = 0
func select_row() -> void:
    if board[0] == 1 and board[1] == 1 and board[2] == 1:
        for i in range(3): board[i] = 0
        score += 30
func _unhandled_input(event: InputEvent) -> void:
    if event is InputEventMouseButton and event.pressed: select_row()
func _physics_process(_delta: float) -> void:
    tick += 1
    if tick == 40: select_row()
    label.text = "PUZZLE FIXTURE | three-cell match | score %d" % score
    queue_redraw()
    if tick == 20: snap("before.png")
    if tick == 46: snap("after.png")
    if tick == 90:
        if score != 30 or board[0] != 0:
            push_error("Puzzle resolution failed");get_tree().quit(1)
        else:
            print("GDS_FIXTURE_PASS puzzle: match resolved once; no mobile-device usability claim")
            get_tree().quit()
func _draw() -> void:
    var colors: Array[Color] = [Color("28364c"), Color("4edada"), Color("f7b955"), Color("bd9aff")]
    for i in range(9):
        draw_rect(Rect2(205 + (i % 3) * 78, 92 + (i / 3) * 72, 64, 60), colors[board[i]])
