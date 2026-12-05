extends SceneTree

const LABEL := "orbit-0001-biosphere-last-light"
const PATH := "user://workbench/setup-orbit-0001-biosphere-last-light.json"
var host: Control
var wb: Control

func _initialize() -> void:
	launch.call_deferred()

func refuse(message: String) -> void:
	printerr("BIOSPHERE LOAD FAILED: "+message)
	quit(1)

func wait_for(pred: Callable, limit_ms: int) -> bool:
	var deadline := Time.get_ticks_msec()+limit_ms
	while Time.get_ticks_msec()<deadline:
		if pred.call(): return true
		if is_instance_valid(host) and host.simulation_worker.has_failed(): return false
		await process_frame
	return pred.call()

func idle() -> bool:
	return is_instance_valid(wb) and not wb.applied.is_empty() and not wb.busy() \
		and host.pending_microscenario_apply.is_empty() and not host.simulation_worker.paint_state().busy

func launch() -> void:
	if not FileAccess.file_exists(PATH):
		refuse("Map is not installed at "+ProjectSettings.globalize_path(PATH)); return
	var has_coupling_script := false
	for global_class in ProjectSettings.get_global_class_list():
		if global_class.get("class") == &"CyberRigidBodyCoupling":
			has_coupling_script = true
			break
	if not has_coupling_script:
		refuse("Evaluator script classes not registered. Run the evaluator’s first-run Godot import."); return
	for native_class in ["CyberNativeCellWorld", "CyberDemoBridge"]:
		if not ClassDB.class_exists(native_class):
			refuse("Evaluator native class not registered: "+native_class+". Check the first-run import and the bundled native DLL."); return
	var document_script := load("res://scripts/depth/workbench_layer_document.gd") as Script
	if document_script == null or not document_script.can_instantiate():
		refuse("Evaluator failed to compile its Workbench layer reader. See the earlier Godot error."); return
	var payload: Dictionary = document_script.call("read_named", LABEL)
	if not payload.get("layered",false):
		refuse(str(payload.get("error","This file is not a native CYSSTRAT layered save."))); return
	set_meta("cybersand_feature","shared_workbench")
	host = load("res://main.tscn").instantiate()
	root.add_child(host)
	current_scene = host
	wb = host.shared_workbench
	for input: SpinBox in wb._extent: input.value=512
	if not await wait_for(idle,120000):
		refuse("Ordinary Workbench did not finish starting: "+str(wb.message)); return
	wb._name.text=LABEL
	if not wb.load_setup():
		refuse(str(wb.message)); return
	if not await wait_for(func() -> bool:
		return idle() and wb.strata != null and wb.strata.has_document() and host.physical_actor_session != null,120000):
		refuse("Native map admission did not complete: "+str(wb.message)); return
	var doc: Dictionary=wb.strata.document()
	var actors: Dictionary=host.physical_actor_session.workbench_actor_state(1)
	if doc.get("extent")!=[1664,960] or doc.planes.size()!=4 or wb.strata.layer_owner.stats().native_world_count!=3 or actors.is_empty():
		refuse("Loaded canvas, actor or four-plane ownership differs from the packaged map."); return
	print("BIOSPHERE READY: 1664x960 / four STRATA planes / real Midge / "+FileAccess.get_sha256(PATH))
	if "--biosphere-check-only" in OS.get_cmdline_user_args():
		host.queue_free()
		await process_frame
		await process_frame
		quit(0)
