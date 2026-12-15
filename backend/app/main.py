from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="ChemLab Engineering Chemistry API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Calculation(BaseModel):
    experiment: int = Field(ge=1, le=8)
    values: dict

POLYMERS = {
 "PVC": ("Thermoplastic", "Vinyl chloride", "Durable, chemical resistant", "Pipes, cable insulation"),
 "PMMA": ("Thermoplastic", "Methyl methacrylate", "Transparent, weather resistant", "Lenses, displays"),
 "Teflon (PTFE)": ("Thermoplastic", "Tetrafluoroethylene", "Low friction, chemical and heat resistant", "Non-stick coatings, seals"),
 "Nylon-6": ("Thermoplastic", "Caprolactam", "Strong, abrasion resistant", "Textiles, gears"),
 "Nylon-6,6": ("Thermoplastic", "Hexamethylenediamine + adipic acid", "High strength, wear resistant", "Tyre cords, components"),
 "Polyester (PET)": ("Thermoplastic", "Ethylene glycol + terephthalic acid", "Strong, transparent", "Fibres, bottles"),
 "Phenol-formaldehyde": ("Thermosetting", "Phenol + formaldehyde", "Hard, heat resistant", "Switches, laminates"),
 "Urea-formaldehyde": ("Thermosetting", "Urea + formaldehyde", "Rigid, electrically insulating", "Plywood adhesive"),
 "Buna-N": ("Elastomer", "Butadiene + acrylonitrile", "Oil and fuel resistant", "Fuel hoses, seals"),
 "Buna-S": ("Elastomer", "Butadiene + styrene", "Abrasion resistant", "Tyres, footwear"),
 "PLA": ("Biodegradable thermoplastic", "Lactic acid", "Compostable under suitable industrial conditions", "Packaging")
}
ELEMENTS = {
1:("H","Hydrogen","1s¹",1,"s",1),2:("He","Helium","1s²",1,"s",2),3:("Li","Lithium","1s² 2s¹",2,"s",1),4:("Be","Beryllium","1s² 2s²",2,"s",2),5:("B","Boron","1s² 2s² 2p¹",2,"p",3),6:("C","Carbon","1s² 2s² 2p²",2,"p",4),7:("N","Nitrogen","1s² 2s² 2p³",2,"p",5),8:("O","Oxygen","1s² 2s² 2p⁴",2,"p",6),9:("F","Fluorine","1s² 2s² 2p⁵",2,"p",7),10:("Ne","Neon","1s² 2s² 2p⁶",2,"p",8),11:("Na","Sodium","1s² 2s² 2p⁶ 3s¹",3,"s",1),12:("Mg","Magnesium","1s² 2s² 2p⁶ 3s²",3,"s",2),13:("Al","Aluminium","1s² 2s² 2p⁶ 3s² 3p¹",3,"p",3),14:("Si","Silicon","1s² 2s² 2p⁶ 3s² 3p²",3,"p",4),15:("P","Phosphorus","1s² 2s² 2p⁶ 3s² 3p³",3,"p",5),16:("S","Sulfur","1s² 2s² 2p⁶ 3s² 3p⁴",3,"p",6),17:("Cl","Chlorine","1s² 2s² 2p⁶ 3s² 3p⁵",3,"p",7),18:("Ar","Argon","1s² 2s² 2p⁶ 3s² 3p⁶",3,"p",8),19:("K","Potassium","1s² 2s² 2p⁶ 3s² 3p⁶ 4s¹",4,"s",1),20:("Ca","Calcium","1s² 2s² 2p⁶ 3s² 3p⁶ 4s²",4,"s",2)
}
def n(v, k):
    try: return float(v[k])
    except (KeyError, TypeError, ValueError): raise ValueError(f"Enter a valid number for {k}.")
@app.get("/")
def root(): return {"service":"ChemLab API","status":"ok","docs":"/docs"}
@app.get("/health")
def health(): return {"status":"healthy"}
@app.get("/api/experiments")
def experiments():
    return [{"id":i,"name":name} for i,name in enumerate(["Water hardness","Boiler treatment","Lubricants","Polymer classification","Electronic configuration","Wavelength conversion","Beer-Lambert law","IR functional groups"],1)]
@app.post("/api/calculate")
def calculate(data: Calculation):
    defaults={"edta":10,"molarity":0.01,"sample":50,"volume":1000,"ca":100,"mg":50,"v40":100,"v100":10,"flash":210,"fire":230,"cloud":-5,"pour":-15,"polymer":"PVC","atomic":6,"wavelength":0.5,"absorbance":0.5,"epsilon":1000,"path":1,"peak":1700}
    v={**defaults,**data.values}; i=data.experiment
    try:
        if i==1:
            edta,m,s=n(v,"edta"),n(v,"molarity"),n(v,"sample")
            if edta<0 or m<0 or s<=0: raise ValueError("Use non-negative EDTA values and a positive sample volume.")
            h=edta*m*100000/s
            return {"title":"Total hardness","value":f"{h:.2f} mg/L as CaCO₃","detail":"Soft" if h<60 else "Moderately hard" if h<120 else "Hard" if h<=180 else "Very hard","formula":"Hardness = V × M × 100000 / S"}
        if i==2:
            vol,ca,mg=n(v,"volume"),n(v,"ca"),n(v,"mg")
            if vol<=0 or ca<0 or mg<0: raise ValueError("Volume must be positive; hardness values cannot be negative.")
            lime=vol*(ca*.74+mg*.58); soda=vol*ca*1.06
            return {"title":"Theoretical chemical estimate","value":f"Lime: {lime:.2f} mg · Soda: {soda:.2f} mg","detail":"Simplified educational estimate only; not an industrial dosing recommendation.","formula":"Lime = V × (0.74 Ca + 0.58 Mg); Soda = V × 1.06 Ca"}
        if i==3:
            a,b=n(v,"v40"),n(v,"v100"); fp,fire=n(v,"flash"),n(v,"fire")
            if a<=0 or b<=0: raise ValueError("Viscosities must be positive.")
            return {"title":"Viscosity ratio","value":f"{a/b:.3f}","detail":f"Fire point {'is' if fire>fp else 'is not'} higher than flash point.","formula":"Viscosity ratio = ν₄₀ / ν₁₀₀","extra":f"Cloud point: {v.get('cloud','Not entered')} °C · Pour point: {v.get('pour','Not entered')} °C"}
        if i==4:
            name=v.get("polymer","PVC"); p=POLYMERS.get(name)
            if not p: raise ValueError("Choose a supported polymer.")
            return {"title":name,"value":p[0],"detail":"Monomer(s): "+p[1],"formula":"Properties: "+p[2],"extra":"Applications: "+p[3]}
        if i==5:
            z=int(n(v,"atomic")); p=ELEMENTS.get(z)
            if not p: raise ValueError("Atomic number must be between 1 and 20.")
            return {"title":p[1]+" ("+p[0]+")","value":"Electronic configuration: "+p[2],"detail":f"Period {p[3]} · {p[4]} block · {p[5]} valence electron(s)","formula":"Aufbau filling order for the first 20 elements."}
        if i==6:
            w=n(v,"wavelength")
            if w<=0: raise ValueError("Wavelength must be positive.")
            f=299792458/(w*1e-6); wn=1/(w*1e-4)
            return {"title":"Wavelength conversion","value":f"{f/1e12:.4f} THz","detail":f"Wavenumber: {wn:.2f} cm⁻¹","formula":"Frequency = c / λ ; wavenumber = 1 / λ (cm)"}
        if i==7:
            a,eps,path=n(v,"absorbance"),n(v,"epsilon"),n(v,"path")
            if a<0 or eps<=0 or path<=0: raise ValueError("Absorbance must be non-negative; ε and path length must be positive.")
            return {"title":"Concentration","value":f"{a/(eps*path):.5g} mol/L","detail":"Calculated using Beer-Lambert law.","formula":"A = εcl ⇒ c = A / (εl)"}
        if i==8:
            peak=n(v,"peak")
            if peak<=0: raise ValueError("IR wavenumber must be positive.")
            group="O–H (assignment range)" if 3200<=peak<=3600 else "C–H (assignment range)" if 2850<=peak<=3000 else "C=O (near 1700 cm⁻¹)" if abs(peak-1700)<=35 else "No match in the assignment sample ranges"
            return {"title":"Probable functional group","value":group,"detail":f"Observed peak: {peak:g} cm⁻¹","formula":"Compare the peak with the assignment reference ranges."}
    except ValueError as e: raise HTTPException(status_code=422,detail=str(e))
    raise HTTPException(status_code=400,detail="Unknown experiment.")
