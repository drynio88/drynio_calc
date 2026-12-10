"""Reference definitions for CCTV modules."""
def field(id, label, default, min=0.001, max=1000000, integer=False):
    return dict(id=id,label=label,default=default,min=min,max=max,integer=integer)

def ref(key):
    return {"input":key}

def op(name,a,b):
    return {"op":name,"args":[a,b]}

def mul(a,b): return op("mul",a,b)
def div(a,b): return op("div",a,b)
def reserve(a): return mul(a,op("add",1,div(ref("reserve"),100)))
def definition(fields,outputs):
    return dict(schema=1,fields=fields,outputs=[dict(label=k,expression=v) for k,v in outputs])

def count(label): return field("count",label,6,1,100000,True)
def margin(default): return field("reserve","Zapas %",default,0,100)
daily = mul(mul(mul(ref("count"),ref("bitrate")),10.8),div(ref("recording"),100))
total = div(mul(daily,ref("days")),1000)
power = mul(ref("count"),ref("watts"))
traffic = mul(ref("count"),ref("bitrate"))
DEFINITIONS = {
    "cctv_storage":definition([count("Kamery"),field("bitrate","Bitrate Mb/s",4),field("days","Dni",14),field("recording","Nagrywanie %",100,0.001,100),margin(20)],[("GB/dzień",daily),("TB",total),("TB z zapasem",reserve(total))]),
    "poe":definition([count("Urządzenia"),field("watts","Moc maks. W",8),margin(25)],[("Moc W",power),("Budżet W",reserve(power))]),
    "bandwidth":definition([count("Kamery"),field("bitrate","Bitrate Mb/s",4),margin(25)],[("Mb/s",traffic),("Mb/s z zapasem",reserve(traffic))]),
    "dori":definition([field("pixels","Piksele poziomo",2560,1,1000000,True),field("width","Szerokość sceny m",10)],[("px/m",div(ref("pixels"),ref("width")))]+[(f"{name} – maks. szerokość sceny m",div(ref("pixels"),threshold)) for name,threshold in (("Detekcja",25),("Obserwacja",62.5),("Rozpoznanie",125),("Identyfikacja",250))]),
}
