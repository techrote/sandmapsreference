extends "res://tools/qualify_workbench_strata2.gd"

# External SceneTree witness. Uses the real Workbench and existing route-host
# input lane. It does not change project scripts, renderer, bodies or forces.
const Lighting = preload("res://scripts/depth/strata_atmosphere_profiles.gd")
const OpticProfiles = preload("res://scripts/depth/strata_optical_profiles.gd")
const NAME := "orbit-0001-biosphere-last-light"
var source: Dictionary


func run() -> void:
	scene_id = NAME
	phase = OS.get_environment("O1_MODE")
	output = OS.get_environment("STRATA_EVIDENCE")
	diagnostic_headless = DisplayServer.get_name() == "headless"
	record = {"schema":"orbit0001-engine-witness-v1","completed":false,
		"source_revision":OS.get_environment("CYBERSAND_SOURCE_REVISION"),
		"godot":Engine.get_version_info().string,"display":DisplayServer.get_name(),"phase":phase}
	if not output.is_empty(): DirAccess.make_dir_recursive_absolute(output)
	var raw: Variant = JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("O1_SOURCE")))
	if not check(raw is Dictionary and raw.get("format")=="orbit0001-lastlight-authoring-v1","authored source opened"):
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
		doc.presentation.parallax_strength = .20
		doc.presentation.fog_strength = .23
		for p: Dictionary in doc.planes:
			if p.id != "play":
				p.rectangles = source.planes[p.id]
		Document.plane(doc,"scripted").opacity = .99
		Document.plane(doc,"effects").opacity = .83
		Document.plane(doc,"background").opacity = .91
		doc.atmosphere = Lighting.canonical(source.atmosphere)
		var style := OpticProfiles.configuration("cinematic_deep_focus")
		style.profile = "last_light"
		style.planes.scripted.tint = [1.10,1.03,0.92]
		style.planes.effects.tint = [0.88,0.97,1.08]
		style.planes.background.tint = [0.90,0.98,1.15]
		style.planes.effects.brightness = 0.88
		style.planes.background.brightness = 0.91
		style.planes.background.participates = false
		style.illumination = .76
		style.atmosphere = .24
		doc = Document.with_optics(doc,style)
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
	var live: Dictionary = strata.document()
	check(int(live.version)==3 and bool(live.optics.enabled) and live.optics.profile=="last_light","authored optical profile survives admission")
	check(live.atmosphere.enabled==true and live.atmosphere.effects.size()==12,"all twelve native atmosphere regions survive admission")
	check(JSON.stringify(Lighting.canonical(source.atmosphere),"",true,true)==JSON.stringify(Lighting.canonical(live.atmosphere),"",true,true),"exact authored light regions and settings survive admission")
	record.presentation = {"version":live.version, "optics":live.optics.profile, "atmosphere_regions":live.atmosphere.effects.size()}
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
		var lit: Image = await capture("engine-overview")
		check(strata.set_atmosphere_settings({"enabled":false}),"native fixture effects can be turned off")
		var bare: Image = await capture("lighting-off")
		check(lit.get_data()!=bare.get_data(),"native light regions change the rendered view")
		check(strata.set_atmosphere_settings({"enabled":true}),"native fixture effects restored after comparison")
		for view: Array in [["conservatory",32,29],["crown-bridge",560,212],["seed-bank",1090,357],["floodline",510,625]]:
			wb._set_view(Vector2(view[1],view[2]),Vector2i(580,300))
			await capture(view[0])
		wb._set_view(Vector2(461,118),Vector2i(900,490))
		var composite := await capture("occlusion-composite")
		check(strata.set_layer_option("scripted","visible",false),"native scripted visibility toggles")
		var hidden := await capture("occlusion-scripted-hidden")
		check(composite.get_data()!=hidden.get_data(),"actual framebuffer differs without rear roots and facets")
		strata.set_layer_option("scripted","visible",true)
	if phase == "contact":
		await deck_contact()
	if phase == "tank":
		await tank_witness()
	if phase in ["upper","lower"]:
		var route := "Crown Bridge" if phase=="upper" else "Floodline Return"
		await fly(route,source.routes[route].native_points)
	finish()

func tank_witness() -> void:
	if not check(wb.toggle_pause(), "ordinary Workbench runs the native basin"): return
	var start := int(host.latest_snapshot.tick_index)
	if not await until(func() -> bool: return int(host.latest_snapshot.tick_index) >= start+360, "360 actual native basin ticks", 75000): return
	check(wb.toggle_pause(), "ordinary Workbench pauses the basin")
	if not await until(idle, "water world settled before readback"): return
	var actual := await play_bytes()
	var extent := Vector2i(int(source.extent[0]),int(source.extent[1]))
	if not check(actual.size()==extent.x*extent.y*2,"complete final basin readback"): return
	var occupied := 0
	var outside := 0
	var xmin := extent.x
	var xmax := 0
	for y in extent.y:
		for x in extent.x:
			if actual[(y*extent.x+x)*2]!=3 or actual[(y*extent.x+x)*2+1]!=0: continue
			occupied+=1
			xmin=mini(xmin,x)
			xmax=maxi(xmax,x)
			if x<182 or x>=1118: outside+=1
	check(occupied>0 and outside==0,"water remains inside the retaining walls")
	record.tank = {"duration_ticks":int(host.latest_snapshot.tick_index)-start,
		"last_water_cells":occupied,"water_outside_x_182_through_1117":outside,"x_bounds":[xmin,xmax]}

func control(state: Dictionary, target: Vector2) -> Dictionary:
	var p: Vector2 = state.position
	var velocity: Vector2 = state.linear_velocity
	var gravity := float(state.gravity)
	# Midge profile's unclamped propulsion is 180 cells/s². Force limit/mass
	# is only a cap, not analogue throttle calibration.
	var acceleration := minf(180.0,float(state.force_limit)/maxf(0.001,float(state.mass)))
	var angle := wrapf(float(state.rotation),-PI,PI)
	var demand := Vector2(clampf((target.x-p.x)*0.8,-48.0,48.0),clampf((target.y-p.y)*0.85,-31.0,27.0))
	var ax := (demand.x-velocity.x)*1.45+velocity.x*.22
	var ay := (demand.y-velocity.y)*1.45+velocity.y*.22
	var up := maxf(9.0,gravity-ay)
	var goal_angle := clampf(atan2(ax,up),-0.65,0.65)
	var yaw := clampf((goal_angle-angle)*2.1-float(state.angular_velocity)*.46,-.75,.75)
	var thrust := clampf(up/maxf(1.0,acceleration*maxf(.4,cos(angle))),0.0,1.0)
	# Primary overrides analogue throttle to 1.0 in this fleet controller.
	# Use only the movement axes: equivalent to ordinary analogue flight input.
	return {"move":Vector2(yaw,-thrust),"primary":false,"effort":1.0}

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
	var checkpoint_tick := 0
	while point_i < points.size() and Time.get_ticks_msec()-clock<215000:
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
		if tick%300==0: print("ROUTE_PROGRESS ",phase," tick=",tick," dest=",point_i," pos=",pos)
		if tick-checkpoint_tick > 1250: break
		if pos.distance_to(target)<=7.0:
			checkpoints.append({"waypoint":point_i,"target":points[point_i],"position":[pos.x,pos.y],"tick":tick})
			checkpoint_tick=tick
			print("ROUTE_REACHED ",phase," waypoint=",point_i," tick=",tick," pos=",pos)
			point_i+=1
	host.qualification_action = {}
	check(wb.toggle_pause(),"ordinary Play pauses after route")
	await until(idle,"settled after the route",30000)
	var after := play_identity()
	check(point_i==points.size(),"Midge reaches every waypoint of "+label)
	check(after.native_tick>before.native_tick and after.rapier_tick>before.rapier_tick,"native simulation and Rapier both advance")
	record.route = {"name":label,"targets":points,"reached":checkpoints,"samples":samples,"before":before,"after":after,
		"elapsed_ms":Time.get_ticks_msec()-clock,"scope":"Headless if display is headless; actual ordinary actuator requests and rigid body positions, no teleportation."}

func deck_contact() -> void:
	if not check(wb.select_instance(1) and wb.pilot_instance(1),"ordinary Midge selected for conservatory deck contact"): return
	var session: Node = host.physical_actor_session
	var pose: Dictionary = session.workbench_actor_state(1)
	var start: Vector2 = pose.position
	var native_floor := 222.0
	var target := Vector2(start.x,native_floor+38.0)
	var old := play_identity()
	host.qualification_action = control(pose,target)
	if not check(wb.toggle_pause(),"ordinary Play resumes before a direct floor impact"): return
	var verts: Array = []
	var deadline := Time.get_ticks_msec()+22000
	while is_instance_valid(session) and int(session.tick)<int(old.rapier_tick)+220 and Time.get_ticks_msec()<deadline:
		await process_frame
		pose = session.workbench_actor_state(1)
		if pose.is_empty(): break
		host.qualification_action = control(pose,target)
		if not verts.size() or (int(session.tick)%10==0 and verts.back().tick!=int(session.tick)):
			verts.append({"tick":int(session.tick),"position":[pose.position.x,pose.position.y]})
	host.qualification_action = {}
	check(wb.toggle_pause(),"ordinary Play pauses after direct deck contact")
	await until(idle,"floor contact settle",20000)
	var end: Vector2 = session.workbench_actor_state(1).position
	check(end.y>=native_floor-8 and end.y<native_floor and end.y>start.y+34,"real Midge descends and rests above the native conservatory deck")
	check(verts.all(func(row: Dictionary) -> bool: return float(row.position[1])<native_floor),"no sampled centre crosses the physical deck")
	var identity := play_identity()
	var original: Dictionary = Document.plane(strata.document(),"scripted")
	check(strata.set_layer_option("scripted","visible",false),"existing owner switch hides the decorative plane")
	var hidden: Dictionary = Document.plane(strata.document(),"scripted")
	check(not hidden.visible and hidden.rectangles==original.rectangles,"toggle leaves authored scripted geometry intact")
	stable_identity(identity,play_identity(),"decorative visibility switch")
	check(strata.set_layer_option("scripted","visible",true),"scripted visibility restores")
	record.contact = {"start":[start.x,start.y],"end":[end.x,end.y],"deck_top":native_floor,"samples":verts,
		"scope":"Actual Rapier contact and native visibility state; no framebuffer assertion in headless mode."}
