--tiles
data:extend({
	{
		type = "recipe",
		name = "y_path_labor",
		categories = { "yir_rc_tiles" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 4 },
		},
		results = {
			{ type = "item", name = "y_path_labor", amount = 12 },
		},
		icon_size = 32,
	},
	{
		type = "recipe",
		name = "y_path_science",
		categories = { "yir_rc_tiles" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "iron-stick", amount = 8 },
		},
		results = {
			{ type = "item", name = "y_path_science", amount = 2 },
		},
		icon_size = 32,
	},
	{
		type = "recipe",
		name = "y_tring",
		categories = { "yir_rc_tiles" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "yir_color_white", amount = 1 },
			{ type = "item", name = "iron-plate", amount = 4 },
		},
		results = {
			{ type = "item", name = "y_tring", amount = 4 },
		},
		icon_size = 32,
	},
	{
		type = "recipe",
		name = "y_path_checker",
		categories = { "yir_rc_tiles" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 4 },
			{ type = "item", name = "coal", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_path_checker", amount = 8 },
		},
		icon_size = 32,
	},
	{
		type = "recipe",
		name = "y_tgb",
		categories = { "yir_rc_tiles" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "yir_color_white", amount = 1 },
			{ type = "item", name = "steel-plate", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_tgb", amount = 8 },
		},
		icon_size = 32,
	},
	{
		type = "recipe",
		name = "yir_brick1_tile",
		energy_required = 2,
		enabled = false,
		ingredients = {
			{ type = "item", name = "stone-brick", amount = 4 },
			{ type = "item", name = "yir_color_red", amount = 1 },
		},
		results = { { type = "item", name = "yir_brick1_tile", amount = 12 } },
		categories = { "yir_rc_tiles" },
		order = "brick-1",
	},
	{
		type = "recipe",
		name = "yir_brick2_tile",
		energy_required = 2,
		enabled = false,
		ingredients = {
			{ type = "item", name = "stone-brick", amount = 4 },
			{ type = "item", name = "yir_color_red", amount = 1 },
		},
		results = { { type = "item", name = "yir_brick2_tile", amount = 12 } },
		categories = { "yir_rc_tiles" },
		order = "brick-2",
	},
	{
		type = "recipe",
		name = "yir_grating_tile",
		energy_required = 2,
		enabled = false,
		ingredients = {
			{ type = "item", name = "iron-stick", amount = 6 },
		},
		results = { { type = "item", name = "yir_grating_tile", amount = 3 } },
		categories = { "yir_rc_tiles" },
	},
	{
		type = "recipe",
		name = "yir_muster1_tile",
		energy_required = 2,
		enabled = false,
		ingredients = {
			{ type = "item", name = "stone", amount = 4 },
			{ type = "item", name = "coal", amount = 1 },
		},
		results = { { type = "item", name = "yir_muster1_tile", amount = 8 } },
		categories = { "yir_rc_tiles" },
		order = "ground-3",
	},
	{
		type = "recipe",
		name = "yir_stony_tile",
		energy_required = 2,
		enabled = false,
		ingredients = {
			{ type = "item", name = "stone-brick", amount = 4 },
		},
		results = { { type = "item", name = "yir_stony_tile", amount = 4 } },
		categories = { "yir_rc_tiles" },
	},
	{
		type = "recipe",
		name = "yir_metal2_tile",
		energy_required = 2,
		enabled = false,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 1 },
		},
		results = { { type = "item", name = "yir_metal2_tile", amount = 4 } },
		categories = { "yir_rc_tiles" },
	},
	{
		type = "recipe",
		name = "yir_metal3_tile",
		energy_required = 2,
		enabled = false,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 1 },
		},
		results = { { type = "item", name = "yir_metal3_tile", amount = 4 } },
		categories = { "yir_rc_tiles" },
	},
	{
		type = "recipe",
		name = "yir_metal4_tile",
		energy_required = 2,
		enabled = false,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 1 },
		},
		results = { { type = "item", name = "yir_metal4_tile", amount = 4 } },
		categories = { "yir_rc_tiles" },
	},
})
--locos
data:extend({
	{
		type = "recipe",
		name = "yir_loco_fut_red",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "yir_future_coin", amount = 15 },
			{ type = "item", name = "yir_frame_loco_future", amount = 3 },
			{ type = "item", name = "yir_radsatz_locos", amount = 6 },
			{ type = "item", name = "yir_color_red", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_loco_fut_red", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_steam_wt450",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 1,
		ingredients = {
			{ type = "item", name = "y_loco_ses_std", amount = 1 },
			{ type = "item", name = "y_wagon_tender_black", amount = 1 },
			{ type = "item", name = "yir_coin", amount = 4 },
		},
		results = {
			{ type = "item", name = "y_loco_steam_wt450", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_loco_del_KR",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_diesel_coin", amount = 5 },
			{ type = "item", name = "yir_frame_loco_diesel", amount = 2 },
			{ type = "item", name = "yir_radsatz_locos", amount = 6 },
			{ type = "item", name = "yir_color_blue", amount = 8 },
			{ type = "item", name = "yir_color_white", amount = 4 },
		},
		results = {
			{ type = "item", name = "yir_loco_del_KR", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_loco_fesw_op",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "yir_future_coin", amount = 15 },
			{ type = "item", name = "yir_frame_loco_future", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "yir_loco_fesw_op", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_desw",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_loco_diesel", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_green", amount = 5 },
			{ type = "item", name = "yir_diesel_coin", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_loco_desw", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_desw_orange",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_loco_diesel", amount = 1 },
			{ type = "item", name = "yir_diesel_coin", amount = 1 },
			{ type = "item", name = "yir_color_red", amount = 3 },
			{ type = "item", name = "yir_color_green", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_loco_desw_orange", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_desw_blue",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_diesel_coin", amount = 1 },
			{ type = "item", name = "yir_frame_loco_diesel", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_black", amount = 2 },
			{ type = "item", name = "yir_color_blue", amount = 3 },
		},
		results = {
			{ type = "item", name = "y_loco_desw_blue", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_ses_std",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "yir_frame_loco_steam", amount = 1 },
			{ type = "item", name = "yir_color_black", amount = 4 },
			{ type = "item", name = "yir_color_white", amount = 1 },
			{ type = "item", name = "yir_radsatz_locos", amount = 3 },
			{ type = "item", name = "yir_coin", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_loco_ses_std", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_ses_red",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "yir_frame_loco_steam", amount = 1 },
			{ type = "item", name = "yir_color_red", amount = 5 },
			{ type = "item", name = "yir_radsatz_locos", amount = 3 },
			{ type = "item", name = "yir_coin", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_loco_ses_red", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_emd1500black_v2",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_diesel_coin", amount = 1 },
			{ type = "item", name = "yir_frame_loco_diesel", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_blue", amount = 4 },
			{ type = "item", name = "yir_color_green", amount = 4 },
		},
		results = {
			{ type = "item", name = "y_loco_emd1500black_v2", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_emd1500blue_v2",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_diesel_coin", amount = 1 },
			{ type = "item", name = "yir_frame_loco_diesel", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_blue", amount = 8 },
		},
		results = {
			{ type = "item", name = "y_loco_emd1500blue_v2", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_loco_del_mk1400",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_diesel_coin", amount = 5 },
			{ type = "item", name = "yir_frame_loco_diesel", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_red", amount = 4 },
			{ type = "item", name = "yir_color_green", amount = 4 },
		},
		results = {
			{ type = "item", name = "yir_loco_del_mk1400", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_loco_sel_blue",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_loco_steam", amount = 2 },
			{ type = "item", name = "yir_radsatz_locos", amount = 3 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 1 },
			{ type = "item", name = "yir_color_blue", amount = 8 },
			{ type = "item", name = "yir_coin", amount = 5 },
		},
		results = {
			{ type = "item", name = "yir_loco_sel_blue", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_loco_de_bluegray",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_diesel_coin", amount = 5 },
			{ type = "item", name = "yir_frame_loco_diesel", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 6 },
			{ type = "item", name = "yir_color_blue", amount = 6 },
			{ type = "item", name = "yir_color_red", amount = 2 },
		},
		results = {
			{ type = "item", name = "yir_loco_de_bluegray", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_fs_steam_green",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_coin", amount = 5 },
			{ type = "item", name = "yir_frame_loco_steam", amount = 2 },
			{ type = "item", name = "yir_color_green", amount = 8 },
			{ type = "item", name = "yir_radsatz_locos", amount = 3 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_loco_fs_steam_green", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_emd3000_white",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_diesel_coin", amount = 5 },
			{ type = "item", name = "yir_frame_loco_diesel", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_white", amount = 8 },
		},
		results = {
			{ type = "item", name = "y_loco_emd3000_white", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_emd1500blue",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_diesel_coin", amount = 1 },
			{ type = "item", name = "yir_frame_loco_diesel", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_blue", amount = 8 },
		},
		results = {
			{ type = "item", name = "y_loco_emd1500blue", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_loco_emd1500black",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_loco_diesel", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_black", amount = 8 },
			{ type = "item", name = "yir_diesel_coin", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_loco_emd1500black", amount = 1 },
		},
	},
})
--buildings
data:extend({
	{
		type = "recipe",
		name = "yir_future_monument",
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "steel-plate", amount = 50 },
			{ type = "item", name = "logistic-science-pack", amount = 30 },
			{ type = "item", name = "production-science-pack", amount = 20 },
			{ type = "item", name = "utility-science-pack", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_future_monument", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_diesel_monument",
		categories = { "crafting" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "steel-plate", amount = 20 },
			{ type = "item", name = "engine-unit", amount = 10 },
			{ type = "item", name = "storage-tank", amount = 2 },
			{ type = "item", name = "iron-gear-wheel", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_diesel_monument", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_factory_chemical",
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 10 },
			{ type = "item", name = "steel-plate", amount = 10 },
			{ type = "item", name = "iron-gear-wheel", amount = 10 },
			{ type = "item", name = "yir_brick1_tile", amount = 35 },
		},
		results = {
			{ type = "item", name = "yir_factory_chemical", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_factory_loco",
		categories = { "crafting" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "assembling-machine-2", amount = 10 },
			{ type = "item", name = "steel-plate", amount = 75 },
			{ type = "item", name = "steel-furnace", amount = 5 },
			{ type = "item", name = "stone-brick", amount = 100 },
		},
		results = {
			{ type = "item", name = "yir_factory_loco", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_factory_wagon",
		categories = { "crafting" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "assembling-machine-2", amount = 10 },
			{ type = "item", name = "steel-plate", amount = 75 },
			{ type = "item", name = "steel-furnace", amount = 5 },
			{ type = "item", name = "stone-brick", amount = 100 },
		},
		results = {
			{ type = "item", name = "yir_factory_wagon", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_factory_tiles",
		categories = { "crafting" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "stone-brick", amount = 30 },
			{ type = "item", name = "stone-furnace", amount = 5 },
			{ type = "item", name = "steel-plate", amount = 20 },
			{ type = "item", name = "transport-belt", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_factory_tiles", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_factory_material",
		categories = { "crafting" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "engine-unit", amount = 5 },
			{ type = "item", name = "stone-brick", amount = 30 },
			{ type = "item", name = "steel-plate", amount = 25 },
			{ type = "item", name = "steel-furnace", amount = 5 },
		},
		results = {
			{ type = "item", name = "yir_factory_material", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_factory_stuff",
		categories = { "crafting" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "boiler", amount = 10 },
			{ type = "item", name = "steam-engine", amount = 5 },
			{ type = "item", name = "stone-brick", amount = 50 },
			{ type = "item", name = "steel-plate", amount = 20 },
		},
		results = {
			{ type = "item", name = "yir_factory_stuff", amount = 1 },
		},
	},
})
data:extend({
	{
		type = "recipe",
		name = "yir_fuel_fluid_u3",
		categories = { "yir_fuel" },
		enabled = false,
		energy_required = 2,
		ingredients = {
			{ type = "fluid", name = "petroleum-gas", amount = 160 },
		},
		results = {
			{ type = "item", name = "yir_fuel_fluid_u2", amount = 100 },
		},
		order = "j",
	},
	{
		type = "recipe",
		name = "yir_fuel_fluid_u2",
		categories = { "yir_fuel" },
		enabled = false,
		energy_required = 2,
		ingredients = {
			{ type = "fluid", name = "light-oil", amount = 80 },
		},
		results = {
			{ type = "item", name = "yir_fuel_fluid_u2", amount = 100 },
		},
		order = "h",
	},
	{
		type = "recipe",
		name = "yir_fuel_fluid_u1",
		categories = { "yir_fuel" },
		enabled = false,
		energy_required = 2,
		ingredients = {
			{ type = "fluid", name = "heavy-oil", amount = 160 },
		},
		results = {
			{ type = "item", name = "yir_fuel_fluid_u2", amount = 100 },
		},
		order = "i",
	},
	-- Keep the optional fuels within the 100 MJ yield of the original recipes for 160 fluid.
	{
		type = "recipe",
		name = "yir_fuel_oil_unit",
		categories = { "yir_fuel" },
		enabled = false,
		energy_required = 2,
		ingredients = {
			{ type = "fluid", name = "heavy-oil", amount = 160 },
		},
		results = {
			{ type = "item", name = "yir_fuel_fluid_u1", amount = 33 },
		},
		order = "i-a",
	},
	{
		type = "recipe",
		name = "yir_fuel_gas_unit",
		categories = { "yir_fuel" },
		enabled = false,
		energy_required = 2,
		ingredients = {
			{ type = "fluid", name = "petroleum-gas", amount = 160 },
		},
		results = {
			{ type = "item", name = "yir_fuel_fluid_u3", amount = 50 },
		},
		order = "j-a",
	},
	{
		type = "recipe",
		name = "yir_fuel_energy_u1",
		categories = { "advanced-crafting", "yir_fuel" },
		enabled = false,
		energy_required = 5,
		ingredients = {},
		results = {
			{ type = "item", name = "yir_fuel_energy_u1", amount = 1 },
		},
		order = "k",
	},
	{
		type = "recipe",
		name = "yir_fuel_diesel",
		categories = { "yir_fuel" },
		enabled = false,
		energy_required = 2,
		ingredients = {
			{ type = "fluid", name = "petroleum-gas", amount = 16 },
			{ type = "fluid", name = "light-oil", amount = 8 },
			{ type = "item", name = "iron-plate", amount = 2 },
		},
		results = {
			{ type = "item", name = "yir_fuel_diesel", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_coin",
		categories = { "yir_rc_stuff" },
		enabled = false,
		energy_required = 300,
		ingredients = {
			{ type = "item", name = "logistic-science-pack", amount = 50 },
			{ type = "item", name = "automation-science-pack", amount = 50 },
			{ type = "item", name = "yir_fuel_coks", amount = 50 },
		},
		results = {
			{ type = "item", name = "yir_coin", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_lamp_clock",
		categories = { "crafting" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "iron-gear-wheel", amount = 8 },
			{ type = "item", name = "iron-stick", amount = 5 },
			{ type = "item", name = "yir_color_white", amount = 5 },
		},
		results = {
			{ type = "item", name = "yir_lamp_clock", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_lamp_old1",
		categories = { "crafting" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "small-lamp", amount = 2 },
			{ type = "item", name = "iron-stick", amount = 5 },
		},
		results = {
			{ type = "item", name = "yir_lamp_old1", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_lamp_modern",
		categories = { "crafting" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "small-lamp", amount = 5 },
			{ type = "item", name = "steel-plate", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_lamp_modern", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_future_coin",
		categories = { "yir_rc_future_monument" },
		enabled = false,
		energy_required = 300,
		ingredients = {
			{ type = "item", name = "utility-science-pack", amount = 50 },
			{ type = "item", name = "plastic-bar", amount = 50 },
		},
		results = {
			{ type = "item", name = "yir_future_coin", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_diesel_coin",
		categories = { "yir_rc_diesel_monument" },
		enabled = false,
		energy_required = 300,
		ingredients = {
			{ type = "item", name = "chemical-science-pack", amount = 50 },
			{ type = "fluid", name = "light-oil", amount = 50 },
		},
		results = {
			{ type = "item", name = "yir_diesel_coin", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_fuel_coks",
		categories = { "chemistry" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "coal", amount = 4 },
		},
		results = {
			{ type = "item", name = "yir_fuel_coks", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_frame_loco_future",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 45,
		ingredients = {
			{ type = "item", name = "processing-unit", amount = 15 },
			{ type = "item", name = "electric-engine-unit", amount = 10 },
			{ type = "item", name = "iron-plate", amount = 25 },
			{ type = "item", name = "steel-plate", amount = 15 },
			{ type = "item", name = "copper-cable", amount = 80 },
		},
		results = {
			{ type = "item", name = "yir_frame_loco_future", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_frame_loco_diesel",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 30,
		ingredients = {
			{ type = "item", name = "storage-tank", amount = 1 },
			{ type = "item", name = "steel-plate", amount = 10 },
			{ type = "item", name = "engine-unit", amount = 10 },
			{ type = "item", name = "iron-plate", amount = 20 },
			{ type = "item", name = "iron-gear-wheel", amount = 10 },
			{ type = "item", name = "electronic-circuit", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_frame_loco_diesel", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_frame_loco_steam",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 15,
		ingredients = {
			{ type = "item", name = "boiler", amount = 2 },
			{ type = "item", name = "iron-plate", amount = 15 },
			{ type = "item", name = "steel-plate", amount = 5 },
			{ type = "item", name = "storage-tank", amount = 1 },
			{ type = "item", name = "steam-engine", amount = 2 },
		},
		results = {
			{ type = "item", name = "yir_frame_loco_steam", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_frame_waggon",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 15,
		ingredients = {
			{ type = "item", name = "steel-plate", amount = 15 },
			{ type = "item", name = "iron-plate", amount = 15 },
			{ type = "item", name = "wood", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_radsatz_locos",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 30,
		ingredients = {
			{ type = "item", name = "yir_color_red", amount = 10 },
			{ type = "item", name = "steel-plate", amount = 15 },
		},
		results = {
			{ type = "item", name = "yir_radsatz_locos", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_radsatz_waggon",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 30,
		ingredients = {
			{ type = "item", name = "yir_color_black", amount = 10 },
			{ type = "item", name = "steel-plate", amount = 40 },
		},
		results = {
			{ type = "item", name = "yir_radsatz_waggon", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_color_white",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "stone", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_color_white", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_color_green",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "wood", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_color_green", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_color_black",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "coal", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_color_black", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_color_blue",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "iron-ore", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_color_blue", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_color_red",
		categories = { "yir_rc_material" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "copper-ore", amount = 10 },
		},
		results = {
			{ type = "item", name = "yir_color_red", amount = 1 },
		},
	},
})
--wagons
data:extend({
	{
		type = "recipe",
		name = "yir_4acw_vc",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "steel-plate", amount = 16 },
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_green", amount = 8 },
			{ type = "item", name = "yir_future_coin", amount = 15 },
		},
		results = {
			{ type = "item", name = "yir_4acw_vc", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_fw4_vc",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "storage-tank", amount = 1 },
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_green", amount = 4 },
			{ type = "item", name = "yir_future_coin", amount = 15 },
		},
		results = {
			{ type = "item", name = "yir_fw4_vc", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_fw4a_tank_oil",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "storage-tank", amount = 1 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_red", amount = 4 },
			{ type = "item", name = "yir_color_green", amount = 4 },
		},
		results = {
			{ type = "item", name = "yir_fw4a_tank_oil", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_wagon_tank_orange_small",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_color_red", amount = 3 },
			{ type = "item", name = "yir_color_white", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "storage-tank", amount = 1 },
		},
		results = {
			{ type = "item", name = "yir_wagon_tank_orange_small", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_wagon_tank_blue_small",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_color_blue", amount = 3 },
			{ type = "item", name = "yir_color_white", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "storage-tank", amount = 1 },
		},
		results = {
			{ type = "item", name = "yir_wagon_tank_blue_small", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_tf",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_green", amount = 6 },
			{ type = "item", name = "steel-chest", amount = 4 },
		},
		results = {
			{ type = "item", name = "yir_4acw_tf", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_mun",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "concrete", amount = 20 },
		},
		results = {
			{ type = "item", name = "yir_4acw_mun", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_gold",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_red", amount = 6 },
			{ type = "item", name = "iron-plate", amount = 16 },
		},
		results = {
			{ type = "item", name = "yir_4acw_gold", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_closed",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_white", amount = 8 },
			{ type = "item", name = "iron-plate", amount = 16 },
		},
		results = {
			{ type = "item", name = "yir_4acw_closed", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_wood",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "wood", amount = 16 },
		},
		results = {
			{ type = "item", name = "yir_4acw_wood", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_stone",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "stone", amount = 16 },
		},
		results = {
			{ type = "item", name = "yir_4acw_stone", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_copper",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "copper-ore", amount = 16 },
		},
		results = {
			{ type = "item", name = "yir_4acw_copper", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_iron",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "iron-ore", amount = 16 },
		},
		results = {
			{ type = "item", name = "yir_4acw_iron", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_coal",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "coal", amount = 16 },
		},
		results = {
			{ type = "item", name = "yir_4acw_coal", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_2acw_wood",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "wood", amount = 8 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "yir_2acw_wood", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_2acw_3blocks",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "concrete", amount = 10 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
		},
		results = {
			{ type = "item", name = "yir_2acw_3blocks", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_trans",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "concrete", amount = 10 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_wagon_trans", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_coal",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "coal", amount = 8 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_wagon_coal", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_copper",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "copper-ore", amount = 8 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_wagon_copper", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_iron",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "iron-ore", amount = 8 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_wagon_iron", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_stone",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "stone", amount = 8 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_wagon_stone", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_purple",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 20,
		ingredients = {
			{ type = "item", name = "steel-plate", amount = 16 },
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_red", amount = 2 },
			{ type = "item", name = "yir_color_blue", amount = 2 },
			{ type = "item", name = "yir_color_black", amount = 4 },
			{ type = "item", name = "yir_future_coin", amount = 15 },
		},
		results = {
			{ type = "item", name = "yir_4acw_purple", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_oceanblue",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 16 },
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_blue", amount = 6 },
		},
		results = {
			{ type = "item", name = "yir_4acw_oceanblue", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_4acw_grey",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 16 },
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_black", amount = 8 },
		},
		results = {
			{ type = "item", name = "yir_4acw_grey", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_tank_fm2",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "storage-tank", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_wagon_tank_fm2", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_tank_fm1",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "storage-tank", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_wagon_tank_fm1", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_tender_green",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "iron-plate", amount = 8 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_color_green", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_wagon_tender_green", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_tender_black",
		categories = { "yir_rc_wsl" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "iron-plate", amount = 8 },
			{ type = "item", name = "yir_color_black", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_wagon_tender_black", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_hopper_yellow",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 8 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_color_green", amount = 1 },
			{ type = "item", name = "yir_color_red", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_wagon_hopper_yellow", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_corn_blue",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 8 },
			{ type = "item", name = "yir_color_red", amount = 1 },
			{ type = "item", name = "yir_color_blue", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "y_wagon_corn_blue", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_corn_green",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 8 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_green", amount = 4 },
		},
		results = {
			{ type = "item", name = "y_wagon_corn_green", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_zement_white",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "steel-plate", amount = 8 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_color_white", amount = 3 },
			{ type = "item", name = "yir_color_green", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_wagon_zement_white", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "y_wagon_zement_gray",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "steel-plate", amount = 8 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_color_white", amount = 3 },
			{ type = "item", name = "yir_color_black", amount = 1 },
		},
		results = {
			{ type = "item", name = "y_wagon_zement_gray", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_wagon_tank_orange",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "yir_color_red", amount = 4 },
			{ type = "item", name = "yir_color_green", amount = 4 },
			{ type = "item", name = "storage-tank", amount = 1 },
		},
		results = {
			{ type = "item", name = "yir_wagon_tank_orange", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_wagon_tank_blue",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 10,
		ingredients = {
			{ type = "item", name = "yir_color_blue", amount = 5 },
			{ type = "item", name = "yir_color_white", amount = 3 },
			{ type = "item", name = "yir_frame_waggon", amount = 2 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
			{ type = "item", name = "storage-tank", amount = 1 },
		},
		results = {
			{ type = "item", name = "yir_wagon_tank_blue", amount = 1 },
		},
	},
	{
		type = "recipe",
		name = "yir_wagon2a_closed",
		categories = { "yir_rc_wsw" },
		enabled = false,
		energy_required = 5,
		ingredients = {
			{ type = "item", name = "iron-plate", amount = 8 },
			{ type = "item", name = "yir_frame_waggon", amount = 1 },
			{ type = "item", name = "yir_radsatz_waggon", amount = 2 },
		},
		results = {
			{ type = "item", name = "yir_wagon2a_closed", amount = 1 },
		},
	},
})
