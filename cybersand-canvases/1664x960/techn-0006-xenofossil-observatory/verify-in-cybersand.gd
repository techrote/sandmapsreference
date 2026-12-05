extends "res://tools/qualify_workbench_strata2.gd"

# External SceneTree witness. Uses the real Workbench and existing route-host
# input lane. It does not change project scripts, renderer, bodies or forces.
const NAME := "techn-0006-xenofossil-observatory"
var source: Dictionary
var trace: Dictionary = {}

func run() -> void:
	scene_id = NAME
	phase = OS.get_environment("OBS_MODE")
	output = OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless = DisplayServer.get_name() == "headless"
	record = {"schema":"techn0006-engine-witness-v1","completed":false,
		"source_revision":OS.get_environment("CYBERSAND_SOURCE_REVISION"),
		"godot":Engine.get_version_info().string,"display":DisplayServer.get_name(),"phase":phase}
	if not output.is_empty(): DirAccess.make_dir_recursive_absolute(output)
	var raw: Variant = JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("OBS_SOURCE")))
	if not check(raw is Dictionary and raw.get("format")=="techn0006-authoring-v1","authored source opened"):
		finish(); return
	source = raw
	set_meta("cybersand_feature","shared_workbench")
	if not diagnostic_headless: root.size = Vector2i(1360,900)
	host = load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene = host
	wb = host.shared_workbench
	for control: SpinBox in wb._extent: control.value = 512
	if not await until(idle,"ordinary Workbench bootstraps",120000): finish(); return
	strata = wb.ensure_strata()
	if phase == "create":
		var extent := Vector2i(source.extent[0],source.extent[1])
		var setup := Setup.fresh(PackedInt32Array(wb.applied.liquid_policy),extent)
		setup.edits = source.planes.play
		setup.actors = [Setup.instance(Setup.Fleet.stable_id(0),1,Vector2(source.spawn[0],source.spawn[1]))]
		setup.selected = 1
		setup.next_id = 2
		var doc := Document.default_document(extent)
		doc.presentation.enabled = true
		doc.presentation.mode = "stack"
		doc.presentation.parallax_strength = .28
		doc.presentation.fog_strength = .18
		for p: Dictionary in doc.planes:
			if p.id != "play":
				p.rectangles = source.planes[p.id]
		Document.plane(doc,"scripted").opacity = .99
		Document.plane(doc,"effects").opacity = .72
		Document.plane(doc,"background").opacity = .91
		var validation := Document.validate(doc)
		var play_validation := Setup.validate(setup)
		if not check(validation.is_empty() and play_validation.is_empty(),"native source schemas: "+validation+" "+play_validation):
			finish(); return
		if not check(strata.load_document({"setup":setup,"document":doc}),"ordinary Workbench accepts new four-plane document"):
			finish(); return
	else:
		wb._name.text = NAME
		if not check(wb.load_setup(),"ordinary named Load accepts CYSSTRAT payload"):
			finish(); return
	if not await until(func() -> bool: return idle() and strata.has_document() and host.physical_actor_session != null,"native authoritative installation completes",120000):
		finish(); return
	var actual := await all_native_hashes()
	record.hashes = actual
	for id: String in IDS:
		check(actual[id] == source.materials[id].sha256_material_le16,"native "+id+" matches offline exact authored fingerprint")
	var pose: Dictionary = host.physical_actor_session.workbench_actor_state(1)
	check(pose.position.distance_to(Vector2(source.spawn[0],source.spawn[1])) < 3.0,"actual Midge adopts dry spawn")
	record.spawn = [pose.position.x,pose.position.y]
	if phase == "create":
		wb._name.text = NAME
		if not check(wb.save_setup(),"ordinary Workbench Save writes the layered package"): finish(); return
		var saved := Document.read_named(NAME)
		check(saved.get("layered",false),"binary CYSSTRAT roundtrip decodes via ordinary reader")
		record.save_path = ProjectSettings.globalize_path(Setup._path(NAME))
	if not diagnostic_headless:
		wb._set_view(Vector2.ZERO,Vector2i(source.extent[0],source.extent[1]))
		await capture("engine-overview")
		for view: Array in [["skull",1060,64],["specimen-lab",20,264],["lower-gantry",600,478],["reservoir",650,650]]:
			wb._set_view(Vector2(view[1],view[2]),Vector2i(580,300))
			await capture(view[0])
		var centre := Vector2(470,86)
		wb._set_view(centre,Vector2i(900,490))
		var composite := await capture("occlusion-composite")
		check(strata.set_layer_option("scripted","visible",false),"native scripted visibility toggles in ordinary host")
		var hidden := await capture("occlusion-scripted-hidden")
		check(composite.get_data()!=hidden.get_data(),"actual framebuffer differs without scripted fossil and rails")
		strata.set_layer_option("scripted","visible",true)
	if phase in ["upper","lower","lookout"]:
		var route := "Upper Research Traverse" if phase=="upper" else ("Lower Winch Loop" if phase=="lower" else "Dry Reservoir Lookout")
		var raw_points: Array = source.routes[route].native_points.duplicate(true)
		if phase=="lookout": raw_points = source.routes["Lower Winch Loop"].native_points.slice(0,5)+raw_points.slice(1)
		await fly(route,raw_points)
	finish()

func control(state: Dictionary, target: Vector2) -> Dictionary:
	var p: Vector2 = state.position
	var velocity: Vector2 = state.linear_velocity
	var gravity := float(state.gravity)
	var acceleration := maxf(1.0,float(state.force_limit)/maxf(0.001,float(state.mass)))
	var angle := wrapf(float(state.rotation),-PI,PI)
	var demand := Vector2(clampf((target.x-p.x)*0.8,-48.0,48.0),clampf((target.y-p.y)*0.85,-31.0,27.0))
	var ax := (demand.x-velocity.x)*1.75
	var ay := (demand.y-velocity.y)*1.75
	var up := maxf(9.0,gravity-ay)
	var goal_angle := clampf(atan2(ax,up),-0.65,0.65)
	var yaw := clampf((goal_angle-angle)*2.1-float(state.angular_velocity)*.46,-.75,.75)
	var thrust := clampf(up/maxf(1.0,acceleration*maxf(.4,cos(angle))),0.0,1.0)
	return {"move":Vector2(yaw,-thrust),"primary":true,"effort":1.0}

func fly(label: String, points: Array) -> void:
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary selects and pilots real Midge"): return
	var session: Node = host.physical_actor_session
	var before := play_identity()
	var clock := Time.get_ticks_msec()
	var point_i := 1
	var first_target := Vector2(points[1][0],points[1][1])
	host.qualification_action = control(session.workbench_actor_state(1),first_target)
	if not check(wb.toggle_pause(),"ordinary Play starts for dry route"): return
	var checkpoints: Array = []
	var samples: Array = []
	var last_tick := -1
	while point_i < points.size() and Time.get_ticks_msec()-clock<155000:
		await process_frame
		if not is_instance_valid(session) or host.simulation_worker.has_failed(): break
		var state: Dictionary = session.workbench_actor_state(1)
		if state.is_empty(): break
		var tick := int(session.tick)
		if tick == last_tick: continue
		last_tick=tick
		var pos: Vector2 = state.position
		var target := Vector2(points[point_i][0],points[point_i][1])
		host.qualification_action = control(state,target)
		if tick%30==0: samples.append({"tick":tick,"point":point_i,"pos":[pos.x,pos.y],"velocity":[state.linear_velocity.x,state.linear_velocity.y]})
		if pos.distance_to(target)<=7.0:
			checkpoints.append({"waypoint":point_i,"target":points[point_i],"position":[pos.x,pos.y],"tick":tick})
			point_i+=1
	host.qualification_action = {}
	check(wb.toggle_pause(),"ordinary Play pauses after route")
	await until(idle,"settled after the route",30000)
	var after := play_identity()
	check(point_i==points.size(),"Midge reaches every waypoint of "+label)
	check(after.native_tick>before.native_tick and after.rapier_tick>before.rapier_tick,"native simulation and Rapier both advance")
	record.route = {"name":label,"targets":points,"reached":checkpoints,"samples":samples,"before":before,"after":after,
		"elapsed_ms":Time.get_ticks_msec()-clock,"scope":"Headless if display is headless; actual ordinary actuator requests and rigid body positions, no teleportation."}
