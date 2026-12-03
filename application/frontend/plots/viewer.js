"use strict";
(async function(){
  const status=document.getElementById("status");
  try{
    const id=new URLSearchParams(location.search).get("id");
    const figures={...globalThis.atlasAM2Figures,...globalThis.atlasALGFigures,...globalThis.atlasATFigures,...globalThis.atlasRPFigures};
    if(!figures||!Object.hasOwn(figures,id))throw Error("Nieznany identyfikator wykresu.");
    if(!globalThis.Plotly)throw Error("Brak lokalnego Plotly. Zainstaluj zależności aplikacji.");
    const {data,layout,controls,compute}=figures[id]();
    const plot=document.getElementById("plot");
    const values=controls?.map(c=>c.value);
    const initial=compute?compute(values):{data};
    if(initial.title)layout.title={...layout.title,text:initial.title};
    if(controls&&compute){
      const panel=document.createElement("div");
      panel.style.cssText="padding:8px;display:flex;flex-wrap:wrap;gap:12px";
      plot.before(panel);
      plot.style.height="calc(100% - 85px)";
      controls.forEach((c,i)=>{
        const label=document.createElement("label"), input=document.createElement("input"), output=document.createElement("span");
        label.textContent=c.label+" ";input.type="range";
        for(const k of ["min","max","step","value"])input[k]=c[k];
        output.textContent=" "+(c.format?c.format(c.value):c.value);
        label.append(input,output);panel.append(label);
        input.addEventListener("input",()=>{
          values[i]=Number(input.value);output.textContent=" "+(c.format?c.format(values[i]):input.value);
          const next=compute(values);
          Plotly.react(plot,next.data,{...layout,title:{...layout.title,text:next.title}},{responsive:true,displaylogo:false});
        });
      });
    }
    status.hidden=true;
    await Plotly.newPlot(document.getElementById("plot"),initial.data,layout,{responsive:true,displaylogo:false});
    document.getElementById("plot").dataset.ready="true";
  }catch(error){status.hidden=false;status.textContent=error.message;}
})();
