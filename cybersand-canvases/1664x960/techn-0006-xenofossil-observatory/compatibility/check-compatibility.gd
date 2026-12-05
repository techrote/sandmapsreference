extends "res://tools/qualify_workbench_strata2.gd"

func run() -> void:
	scene_id = "xenofossil-load-compatibility"
	phase = "compatibility"
	diagnostic_headless = DisplayServer.get_name()=="headless"
	record = {"schema":"xenofossil-load-compatibility-v1","completed":false,
		"revision":OS.get_environment("CYBERSAND_SOURCE_REVISION"),"engine":Engine.get_version_info().string,
		"display":DisplayServer.get_name(),"loads":{}}
	set_meta("cybersand_feature","shared_workbench")
	host=load("res://main.tscn").instantiate()
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	for b: SpinBox in wb._extent: b.value=512
	if not await until(idle,"ordinary Workbench boot",120000): finish(); return
	wb._name.text="negative-authoring-only"
	var wrong: bool=wb.load_setup()
	var refusal: String=wb.message
	record.negative={"accepted":wrong,"message":refusal}
	check(not wrong and refusal.contains("Unsupported starting setup format."),"loading authoring JSON reproduces the reported exact refusal")
	for label: String in ["comparison-water","comparison-tidelock","comparison-mixeda","techn-0006-compatible","techn-0006-strata"]:
		wb._name.text=label
		var accepted: bool=wb.load_setup()
		if not check(accepted,"named Load accepted "+label+": "+str(wb.message)): continue
		if not await until(idle,"native installation "+label,90000): continue
		var layered: bool=is_instance_valid(wb.strata) and wb.strata.has_document()
		var extent := Setup.extent_of(wb.applied)
		var actor_count: int=wb.applied.actors.size()
		record.loads[label]={"extent":[extent.x,extent.y],"layered":layered,"actors":actor_count}
		check(layered==(label=="techn-0006-strata"),"format routed to correct Workbench owner "+label)
		if label.begins_with("techn-0006"):
			check(extent==Vector2i(1664,960),"map extent unchanged "+label)
			var pose: Dictionary=host.physical_actor_session.workbench_actor_state(1)
			check(not pose.is_empty() and pose.position.distance_to(Vector2(126,246))<3.0,"Midge spawned correctly "+label)
			if layered:
				strata=wb.strata
				record.loads[label].hashes=await all_native_hashes()
			else:
				var materials: PackedByteArray=await play_bytes()
				check(materials==reference_bytes(wb.applied.edits,extent),"plain fallback preserves exact Play raster")
				record.loads[label].play_sha256=digest(materials)
			if label=="techn-0006-strata" and record.loads.has("techn-0006-compatible"):
				check(record.loads[label].hashes.play==record.loads["techn-0006-compatible"].play_sha256,"layered and plain Play raster hashes match")
	finish()
