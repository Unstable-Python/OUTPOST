// OUTPOST handheld enclosure - Rev B mechanical planning model
// Units: mm.
// Concept geometry for fit-check planning only. It is not dimensionally validated,
// waterproof, impact-rated, thermally validated, or RF-approved.

$fn = 48;

// External envelope selection.
// "planning" is the current documented battery-compatible superseding envelope.
// "legacy" preserves the original 140 x 65 x 35 target for comparison only.
envelope = "planning";

planning_width = 180;
planning_height = 100;
planning_depth = 65;
legacy_width = 65;
legacy_height = 140;
legacy_depth = 35;

enclosure_width = envelope == "planning" ? planning_width : legacy_width;
enclosure_height = envelope == "planning" ? planning_height : legacy_height;
enclosure_depth = envelope == "planning" ? planning_depth : legacy_depth;

wall_thickness = 2.6;
corner_radius = 8;
rear_cover_thickness = 2.4;
battery_door_thickness = 2.4;

// Battery geometry is unresolved. A qualified pouch-pack drawing must replace
// these named estimates; they are not an approved cell/pack dimension.
battery_cavity_width_est = 130;
battery_cavity_height_est = 47;
battery_cavity_depth_est = 50;

// Display feature geometry is unresolved. These are visual-fit estimates only.
// Replace only with a selected module drawing or measured interface.
display_opening_width_est = 61;
display_opening_height_est = 46;
display_opening_inset_x_est = (enclosure_width - display_opening_width_est) / 2;
display_opening_inset_y_est = enclosure_height - 8 - display_opening_height_est;

// Connector/control/PCB geometry remains provisional until selected drawings exist.
usb_c_opening_width_est = 18;
usb_c_opening_height_est = 10;

// Battery door is derived from the estimated cavity footprint and not pack-approved.
battery_door_width_est = battery_cavity_width_est + 10;
battery_door_height_est = battery_cavity_height_est + 10;

// Rear-cover fastener estimate. No PCB boss or fastener pattern is established.
rear_fastener_diameter = 3.2;
rear_fastener_edge_inset = 8;

module rounded_prism(width, height, depth, radius) {
    hull()
        for (x = [radius, width - radius])
            for (y = [radius, height - radius])
                translate([x, y, 0])
                    cylinder(r = radius, h = depth);
}

module placeholder_usb_c_opening() {
    translate([
        (enclosure_width - usb_c_opening_width_est) / 2,
        -0.2,
        max(wall_thickness, (enclosure_depth - usb_c_opening_height_est) / 2)
    ])
        cube([
            usb_c_opening_width_est,
            3.2,
            usb_c_opening_height_est
        ]);
}

module placeholder_display_opening() {
    translate([
        display_opening_inset_x_est,
        display_opening_inset_y_est,
        -0.2
    ])
        cube([
            display_opening_width_est,
            display_opening_height_est,
            wall_thickness + 0.4
        ]);
}

module estimated_battery_cavity() {
    // Positioned in the lower rear portion. This is an envelope for CAD zoning,
    // not a claim that a pack, holder, connector or insulation arrangement fits.
    translate([
        (enclosure_width - battery_cavity_width_est) / 2,
        8,
        wall_thickness
    ])
        cube([
            battery_cavity_width_est,
            battery_cavity_height_est,
            battery_cavity_depth_est
        ]);
}

module rear_cover_fastener_pattern() {
    for (x = [rear_fastener_edge_inset, enclosure_width - rear_fastener_edge_inset])
        for (y = [rear_fastener_edge_inset, enclosure_height - rear_fastener_edge_inset])
            translate([x, y, -0.2])
                cylinder(d = rear_fastener_diameter, h = rear_cover_thickness + 0.4);
}

module body() {
    difference() {
        rounded_prism(
            enclosure_width,
            enclosure_height,
            enclosure_depth,
            corner_radius
        );

        // Hollow interior. The cavity depth leaves no complete wall at the rear;
        // this is intentionally a concept shell until PCB and component envelopes exist.
        translate([wall_thickness, wall_thickness, wall_thickness])
            rounded_prism(
                enclosure_width - 2 * wall_thickness,
                enclosure_height - 2 * wall_thickness,
                enclosure_depth - wall_thickness + 0.3,
                max(1, corner_radius - wall_thickness)
            );

        placeholder_display_opening();
        placeholder_usb_c_opening();

        // Placeholder rear-cover fastener holes.
        rear_cover_fastener_pattern();

        // Side PTT and TX-lockout placeholders; exact switches and orientations are TBD.
        translate([-0.2, enclosure_height * 0.60, enclosure_depth * 0.45])
            rotate([0, 90, 0])
                cylinder(d = 8, h = 3.2);
        translate([-0.2, enclosure_height * 0.72, enclosure_depth * 0.45])
            rotate([0, 90, 0])
                cylinder(d = 5, h = 3.2);
    }

    // Bezel rails make the display opening visible for fit studies. Their exact
    // stack and retainer geometry require the selected display drawing.
    translate([
        display_opening_inset_x_est - 2,
        display_opening_inset_y_est - 2,
        0
    ])
        cube([display_opening_width_est + 4, 2.2, 1.8]);
    translate([
        display_opening_inset_x_est - 2,
        display_opening_inset_y_est + display_opening_height_est,
        0
    ])
        cube([display_opening_width_est + 4, 2.2, 1.8]);
    translate([
        display_opening_inset_x_est - 2,
        display_opening_inset_y_est,
        0
    ])
        cube([2.2, display_opening_height_est + 2, 1.8]);
    translate([
        display_opening_inset_x_est + display_opening_width_est,
        display_opening_inset_y_est,
        0
    ])
        cube([2.2, display_opening_height_est + 2, 1.8]);

    // Front/rear battery zoning aid only. It is not a cavity or a boss.
    %estimated_battery_cavity();
}

module rear_cover() {
    difference() {
        rounded_prism(
            enclosure_width,
            enclosure_height,
            rear_cover_thickness,
            corner_radius
        );
        rear_cover_fastener_pattern();
    }
}

module battery_door() {
    difference() {
        rounded_prism(
            battery_door_width_est,
            battery_door_height_est,
            battery_door_thickness,
            4
        );
        for (x = [7, battery_door_width_est - 7])
            for (y = [7, battery_door_height_est - 7])
                translate([x, y, -0.2])
                    cylinder(d = 3, h = battery_door_thickness + 0.4);
    }
}

// Independent export modules.
part = "body";

if (part == "body")
    body();
if (part == "rear_cover")
    rear_cover();
if (part == "battery_door")
    battery_door();
