"""Corrugated board calculations in SI units."""
from scripts.cctv_definitions import field, ref, mul, div, op, definition

net = div(mul(ref("net_length"),ref("net_width")),1000000)
gross = div(mul(ref("gross_length"),ref("gross_width")),1000000)
quantity = op("add",ref("quantity"),ref("extra"))
net_total = mul(net,ref("quantity"))
gross_total = mul(gross,quantity)
mass = lambda area: div(mul(area,ref("grammage")),1000)
DEFINITIONS = {
    "board_weight_area": definition([
        field("net_length","Net length (mm)",1200),
        field("net_width","Net width (mm)",800),
        field("gross_length","Gross length (mm)",1220),
        field("gross_width","Gross width (mm)",820),
        field("grammage","Board grammage (g/m²)",500),
        field("quantity","Required sheets",1000,1,1000000,True),
        field("extra","Additional production sheets",20,0,1000000,True),
    ],[
        ("Net area per sheet (m²)",net),
        ("Gross area per sheet (m²)",gross),
        ("Net weight per sheet (kg)",mass(net)),
        ("Gross weight per sheet (kg)",mass(gross)),
        ("Total production sheets",quantity),
        ("Total net area (m²)",net_total),
        ("Total gross area (m²)",gross_total),
        ("Total net weight (kg)",mass(net_total)),
        ("Total gross weight (kg)",mass(gross_total)),
    ])
}
MODULES = [
    ("board_weight_area","Board Weight & Area","Calculate net and gross sheet area and mass from rectangular dimensions, board grammage and sheet counts. Enter gross dimensions including trim; additional sheets are counted separately.","Corrugated Packaging","1.0.0"),
]
