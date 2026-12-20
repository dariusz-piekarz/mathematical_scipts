"use strict";
(async function(){
  const status=document.getElementById("status");
  try{
    const id=new URLSearchParams(location.search).get("id");
    const figures={...globalThis.atlasAM1Figures,...globalThis.atlasAM2Figures,...globalThis.atlasALGFigures,...globalThis.atlasATFigures,...globalThis.atlasRPFigures,...globalThis.atlasAZ1Figures,...globalThis.atlasTSFigures};
    if(!figures||!Object.hasOwn(figures,id))throw Error("Nieznany identyfikator wykresu.");
    if(!globalThis.Plotly)throw Error("Brak lokalnego Plotly. Zainstaluj zależności aplikacji.");
    const {data,layout,controls,compute,incremental}=figures[id]();
    const plot=document.getElementById("plot");
    const values=controls?.map(c=>c.value);
    const initial=compute?compute(values):{data};
    // The viewer's flex layout reserves exactly the space used by the
    // controls. Size to the remaining frame instead of to a factory's old
    // desktop height (which could leave half the chart below the fold).
    const fittedLayout=(state)=>{
      const result={...layout,...state.layoutPatch,autosize:true};
      if(state.title)result.title={...layout.title,...state.layoutPatch?.title,text:state.title};
      delete result.height;delete result.width;
      return result;
    };
    const options={responsive:true,displaylogo:false};
    let previous=initial, pending=false, busy=false, dirty=false;
    const render=async()=>{
      pending=false;
      if(busy)return;
      busy=true;dirty=false;
      try{
        const next=compute(values);
        if(incremental){
          const indices=next.data.map((trace,i)=>trace===previous.data[i]?-1:i).filter(i=>i>=0);
          if(indices.length)await Plotly.restyle(plot,{x:indices.map(i=>next.data[i].x),y:indices.map(i=>next.data[i].y),z:indices.map(i=>next.data[i].z)},indices);
          if(next.title!==previous.title)await Plotly.relayout(plot,{"title.text":next.title});
        }else await Plotly.react(plot,next.data,fittedLayout(next),options);
        previous=next;
      }catch(error){status.hidden=false;status.textContent=error.message;}
      finally{busy=false;if(dirty&&!pending){pending=true;requestAnimationFrame(render);}}
    };
    if(controls&&compute){
      const panel=document.createElement("div");
      panel.className="plot-controls";
      plot.before(panel);
      const syncControls=[];
      controls.forEach((c,i)=>{
        const label=document.createElement("label"), discrete=Array.isArray(c.options);
        const input=document.createElement(discrete?"select":"input"), output=document.createElement("span");
        label.textContent=c.label+" ";
        if(discrete){
          for(const item of c.options){
            const option=document.createElement("option");
            option.value=String(item.value);
            option.textContent=item.label;
            input.append(option);
          }
          input.value=String(c.value);
          label.append(input);
        }else{
          input.type="range";
          for(const k of ["min","max","step","value"])input[k]=c[k];
          output.textContent=" "+(c.format?c.format(c.value):c.value);
          label.append(input,output);
        }
        panel.append(label);
        syncControls.push(()=>{input.disabled=typeof c.enabledWhen==="function"&&!c.enabledWhen(values);});
        input.addEventListener(discrete?"change":"input",()=>{
          values[i]=Number(input.value);output.textContent=" "+(c.format?c.format(values[i]):input.value);
          syncControls.forEach(sync=>sync());
          dirty=true;
          if(!pending&&!busy){pending=true;requestAnimationFrame(render);}
        });
      });
      syncControls.forEach(sync=>sync());
    }
    status.hidden=true;
    await Plotly.newPlot(plot,initial.data,fittedLayout(initial),options);
    document.getElementById("plot").dataset.ready="true";
  }catch(error){status.hidden=false;status.textContent=error.message;}
})();
