"""Data-only engineering calculators; decimal SI units."""
from scripts.cctv_definitions import field, ref, mul, div, definition

energy = div(mul(mul(ref("watts"),ref("hours")),ref("days")),1000)
runtime = div(mul(mul(mul(ref("volts"),ref("ah")),ref("count")),mul(div(ref("usable"),100),div(ref("efficiency"),100))),ref("watts"))
seconds = div(mul(ref("gb"),8000),mul(ref("mbps"),div(ref("efficiency"),100)))
DEFINITIONS = {
    "file_transfer": definition([field("gb","File size (GB)",10),field("mbps","Link speed (Mb/s)",100),field("efficiency","Effective throughput (%)",90,1,100)],[("Seconds",seconds),("Minutes",div(seconds,60)),("Hours",div(seconds,3600))]),
    "energy_cost": definition([field("watts","Power (W)",115,0),field("hours","Hours per day",24,0,24),field("days","Days",30,1,366,True),field("price","Price per kWh",1.1,0)],[("Energy (kWh)",energy),("Total cost (currency units)",mul(energy,ref("price")))]),
    "ups_runtime": definition([field("volts","Battery voltage (V)",12),field("ah","Capacity per battery (Ah)",9),field("count","Identical batteries",2,1,100,True),field("usable","Usable energy (%)",60,1,100),field("efficiency","Conversion efficiency (%)",85,1,100),field("watts","Load (W)",115)],[("Estimated runtime (hours)",runtime),("Estimated runtime (minutes)",mul(runtime,60))]),
    "ohms_law": definition([field("volts","Voltage (V)",12,0),field("ohms","Resistance (ohms)",6)],[("Current (A)",div(ref("volts"),ref("ohms"))),("Power (W)",div(mul(ref("volts"),ref("volts")),ref("ohms")))]),
}
MODULES = [
    ("file_transfer","File Transfer Time","Estimate transfer duration using decimal GB, link speed and effective throughput.","Networking","1.0.0"),
    ("energy_cost","Energy Cost","Estimate electricity consumption and cost for a constant load.","Power","1.0.0"),
    ("ups_runtime","UPS Runtime","Approximate battery runtime; actual runtime depends on discharge rate, battery age and UPS characteristics.","Power","1.0.0"),
    ("ohms_law","Ohm's Law","Calculate current and power from DC voltage and resistance.","Electronics","1.0.0"),
]
