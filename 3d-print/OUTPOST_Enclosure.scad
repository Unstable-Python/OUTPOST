// OUTPOST handheld enclosure — printable concept prototype
// Units: mm. Preliminary fit mock-up; not electronics-ready or waterproof.
$fn=48;
W=70; H=145; D=34; R=8; wall=2.6;

module rounded_prism(w,h,d,r) {
    hull() for (x=[r,w-r], y=[r,h-r])
        translate([x,y,0]) cylinder(r=r,h=d);
}
module body() {
    difference() {
        rounded_prism(W,H,D,R);
        translate([wall,wall,wall])
            rounded_prism(W-2*wall,H-2*wall,D-wall+0.3,5);
        // Recessed display pocket and aperture
        translate([11,70,-0.2]) cube([48,62,1.45]);
        translate([14,73,-0.2]) cube([42,56,3.1]);
        // Speaker grille
        for (i=[0:4]) translate([18,18+i*5,-0.2]) cube([34,1.8,3.1]);
        // Tactile control wells
        for (p=[[18,61],[35,61],[52,61],[35,51]])
            translate([p[0]-3.5,p[1]-3.5,-0.2]) cube([7,7,3.1]);
        // Side PTT and TX lockout apertures
        translate([-0.2,91,12]) rotate([0,90,0]) cylinder(d=8,h=3.2);
        translate([-0.2,76,12]) rotate([0,90,0]) cylinder(d=5,h=3.2);
        // Top antenna connector pass-throughs
        translate([18,H-0.2,18]) rotate([90,0,0]) cylinder(d=10,h=3.2);
        translate([42,H-0.2,18]) rotate([90,0,0]) cylinder(d=10,h=3.2);
        translate([57,H-0.2,18]) rotate([90,0,0]) cylinder(d=6,h=3.2);
        // Bottom USB-C opening
        translate([26,-0.2,11]) cube([18,3.2,10]);
        // Rear cover screw holes
        for (x=[8,W-8], y=[8,H-8])
            translate([x,y,-0.2]) cylinder(d=3.2,h=D+0.5);
    }
    // Internal mounting bosses
    for (x=[8,W-8], y=[8,H-8])
        difference() {
            translate([x,y,wall]) cylinder(d=8,h=8);
            translate([x,y,wall-0.1]) cylinder(d=2.6,h=8.2);
        }
    // Raised screen bezel
    translate([9,68,0]) cube([52,2.2,1.8]);
    translate([9,132,0]) cube([52,2.2,1.8]);
    translate([9,70,0]) cube([2.2,62,1.8]);
    translate([58.8,70,0]) cube([2.2,62,1.8]);
    // Raised tactile button indicators
    for (p=[[18,61],[35,61],[52,61],[35,51]])
        translate([p[0],p[1],0]) cylinder(d=5.5,h=1.2);
}
module rear_cover() {
    difference() {
        rounded_prism(W,H,2.4,8);
        for (x=[8,W-8], y=[8,H-8])
            translate([x,y,-0.2]) cylinder(d=3.2,h=5);
    }
}
module battery_door() {
    difference() {
        rounded_prism(48,78,2.4,4);
        for (x=[7,41], y=[7,71])
            translate([x,y,-0.2]) cylinder(d=3,h=3);
    }
}
part="body";
if (part=="body") body();
if (part=="rear_cover") rear_cover();
if (part=="battery_door") battery_door();
