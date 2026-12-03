"use strict";
globalThis.atlasRPFigures={
  "rp1_06_distributions.html":()=>{
    const compute=([family,mu,sigma])=>{
      const normal=family===0;
      const x=Array.from({length:401},(_,i)=>-12+24*i/400);
      const erf=z=>{const s=Math.sign(z),a=Math.abs(z),t=1/(1+.3275911*a);return s*(1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-a*a));};
      const density=v=>normal?Math.exp(-.5*((v-mu)/sigma)**2)/(sigma*Math.sqrt(2*Math.PI)):v<mu?0:Math.exp(-(v-mu)/sigma)/sigma;
      const cdf=v=>normal?.5*(1+erf((v-mu)/(sigma*Math.SQRT2))):v<mu?0:-Math.expm1(-(v-mu)/sigma);
      return {data:[{type:"scatter",mode:"lines",x,y:x.map(density),name:"Gęstość"},{type:"scatter",mode:"lines",x,y:x.map(cdf),xaxis:"x2",yaxis:"y2",name:"Dystrybuanta"}],title:normal?"Rozkład normalny":"Rozkład wykładniczy przesunięty"};
    };
    const initial=compute([0,0,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{domain:[0,.46],title:"x"},yaxis:{title:"f(x)"},xaxis2:{domain:[.54,1],anchor:"y2",title:"x"},yaxis2:{anchor:"x2",range:[0,1.05],title:"F(x)"},margin:{l:50,r:20,t:50,b:55},showlegend:false},controls:[{label:"Rozkład",min:0,max:1,step:1,value:0,format:v=>v===0?"normalny":"wykładniczy"},{label:"Przesunięcie",min:-3,max:3,step:.25,value:0},{label:"Skala",min:.25,max:2,step:.25,value:1}],compute};
  }
};
