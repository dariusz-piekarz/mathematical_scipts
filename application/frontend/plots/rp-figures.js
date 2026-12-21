"use strict";
const rpDiscreteFigure=(title,controls,distribution)=>{
  const compute=values=>{
    const {x,p}=distribution(values);
    let sum=0;const F=p.map(v=>Math.min(1,sum+=v));
    const lo=x[0]-1,hi=x[x.length-1]+1;
    return {data:[{type:"bar",x,y:p,name:"Masa prawdopodobieństwa",width:.35},{type:"scatter",mode:"lines",x:[lo,...x,hi],y:[0,...F,F[F.length-1]],xaxis:"x2",yaxis:"y2",line:{shape:"hv"},name:"Dystrybuanta"},{type:"scatter",mode:"markers",x,y:F,xaxis:"x2",yaxis:"y2",name:"Wartości dystrybuanty"}],title};
  };
  const initial=compute(controls.map(c=>c.value));
  return {data:initial.data,layout:{title:{text:title},xaxis:{domain:[0,.44],title:"k"},yaxis:{title:"P(X=k)",range:[0,1.05]},xaxis2:{domain:[.56,1],anchor:"y2",title:"x"},yaxis2:{anchor:"x2",range:[0,1.05],title:"F(x)"},showlegend:false,margin:{l:55,r:20,t:50,b:55}},controls,compute};
};
const rpContinuousFigure=(title,controls,distribution)=>{
  const compute=values=>{
    const {x,density,cdf}=distribution(values);
    return {data:[{type:"scatter",mode:"lines",x,y:x.map((v,i)=>{const y=density(v,i);return Number.isFinite(y)?y:null;}),name:"Gęstość"},{type:"scatter",mode:"lines",x,y:x.map(v=>Math.max(0,Math.min(1,cdf(v)))),xaxis:"x2",yaxis:"y2",name:"Dystrybuanta"}],title};
  };
  const initial=compute(controls.map(c=>c.value));
  return {data:initial.data,layout:{title:{text:title},xaxis:{domain:[0,.44],title:"x"},yaxis:{title:"f(x)",rangemode:"tozero"},xaxis2:{domain:[.56,1],anchor:"y2",title:"x"},yaxis2:{anchor:"x2",range:[0,1.05],title:"F(x)"},showlegend:false,margin:{l:55,r:20,t:50,b:55}},controls,compute};
};
const rpLogGamma=z=>{
  const p=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];
  if(z<.5)return Math.log(Math.PI)-Math.log(Math.sin(Math.PI*z))-rpLogGamma(1-z);
  z--;let a=.9999999999998099;for(let i=0;i<p.length;i++)a+=p[i]/(z+i+1);
  const t=z+7.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(a);
};
const rpGammaP=(a,x)=>{
  if(x<=0)return 0;
  const factor=Math.exp(a*Math.log(x)-x-rpLogGamma(a));
  if(x<a+1){let term=1/a,sum=term;for(let n=1;n<1000;n++){term*=x/(a+n);sum+=term;if(Math.abs(term)<Math.abs(sum)*1e-14)break;}return factor*sum;}
  const tiny=1e-300;let b=x+1-a,c=1/tiny,d=1/b,h=d;
  for(let n=1;n<1000;n++){const an=-n*(n-a);b+=2;d=an*d+b;if(Math.abs(d)<tiny)d=tiny;c=b+an/c;if(Math.abs(c)<tiny)c=tiny;d=1/d;const delta=d*c;h*=delta;if(Math.abs(delta-1)<1e-14)break;}
  return 1-factor*h;
};
const rpGammaDistribution=(a,lambda)=>{
  const hi=(a+10*Math.sqrt(a)+10)/lambda;
  const x=[-hi*.05,0,0,...Array.from({length:600},(_,i)=>hi*((i+1)/600)**2)];
  return {x,density:(v,i)=>i<2?0:v===0?(a<1?Infinity:a===1?lambda:0):Math.exp(a*Math.log(lambda)+(a-1)*Math.log(v)-lambda*v-rpLogGamma(a)),cdf:v=>rpGammaP(a,lambda*v)};
};
const rpBetaCF=(a,b,x)=>{
  const tiny=1e-300,guard=v=>Math.abs(v)<tiny?(v<0?-tiny:tiny):v;
  let c=1,d=1/guard(1-(a+b)*x/(a+1)),h=d;
  for(let m=1;m<=500;m++){
    let q=m*(b-m)*x/((a+2*m-1)*(a+2*m));
    d=1/guard(1+q*d);c=guard(1+q/c);h*=d*c;
    q=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));
    d=1/guard(1+q*d);c=guard(1+q/c);const delta=d*c;h*=delta;
    if(Math.abs(delta-1)<1e-14)break;
  }return h;
};
const rpBetaI=(a,b,x)=>{
  if(x<=0)return 0;if(x>=1)return 1;
  const f=Math.exp(rpLogGamma(a+b)-rpLogGamma(a)-rpLogGamma(b)+a*Math.log(x)+b*Math.log1p(-x));
  return x<(a+1)/(a+b+2)?f*rpBetaCF(a,b,x)/a:1-f*rpBetaCF(b,a,1-x)/b;
};
globalThis.atlasRPFigures={
  "rp1_06_pareto.html":()=>rpContinuousFigure("Rozkład Pareta",[{label:"Próg m",min:.5,max:3,step:.25,value:1},{label:"Kształt α",min:.5,max:5,step:.25,value:2}],([xm,a])=>{
    const hi=30;
    const x=[0,xm,xm,...Array.from({length:800},(_,i)=>xm*Math.exp(Math.log(hi/xm)*(i+1)/800))];
    return {x,density:(v,i)=>i<2?0:a/xm*Math.pow(xm/v,a+1),cdf:v=>v<=xm?0:-Math.expm1(a*Math.log(xm/v))};
  }),

  "rp1_06_laplace.html":()=>rpContinuousFigure("Rozkład Laplace'a",[{label:"Położenie μ",min:-3,max:3,step:.25,value:0},{label:"Skala b",min:.25,max:2,step:.25,value:1}],([mu,b])=>{
    const x=Array.from({length:1601},(_,i)=>-20+40*i/1600);
    return {x,density:v=>Math.exp(-Math.abs(v-mu)/b)/(2*b),cdf:v=>v<mu?.5*Math.exp((v-mu)/b):1-.5*Math.exp(-(v-mu)/b)};
  }),

  "rp1_06_weibull.html":()=>rpContinuousFigure("Rozkład Weibulla",[{label:"Kształt k",min:.25,max:5,step:.25,value:2},{label:"Skala b",min:.5,max:5,step:.25,value:1}],([k,b])=>{
    const hi=b*Math.pow(-Math.log(.001),1/k);
    const x=[-b*.25,0,0,...Array.from({length:1000},(_,i)=>b*Math.expm1(Math.log1p(hi/b)*(i+1)/1000))];
    return {x,density:(v,i)=>i<2?0:v===0?(k<1?Infinity:k===1?1/b:0):Math.exp(Math.log(k/b)+(k-1)*Math.log(v/b)-Math.pow(v/b,k)),cdf:v=>v<=0?0:-Math.expm1(-Math.pow(v/b,k))};
  }),

  "rp1_06_fisher.html":()=>rpContinuousFigure("Rozkład Fishera–Snedecora",[{label:"Stopnie swobody d₁",options:[1,2,3,5,10,20,30,50].map(value=>({value,label:String(value)})),value:5},{label:"Stopnie swobody d₂",options:[1,2,3,5,10,20,30,50].map(value=>({value,label:String(value)})),value:10}],([d1,d2])=>{
    const a=d1/2,b=d2/2,q=d1/d2,hi=12;
    const x=[-.5,0,0,...Array.from({length:800},(_,i)=>hi*((i+1)/800)**2)];
    const logC=rpLogGamma(a+b)-rpLogGamma(a)-rpLogGamma(b)+a*Math.log(q);
    return {x,density:(v,i)=>i<2?0:v===0?(a<1?Infinity:a===1?Math.exp(logC):0):Math.exp(logC+(a-1)*Math.log(v)-(a+b)*Math.log1p(q*v)),cdf:v=>v<=0?0:rpBetaI(a,b,q*v/(1+q*v))};
  }),

  "rp1_06_lognormal.html":()=>rpContinuousFigure("Rozkład logarytmiczno-normalny",[{label:"Położenie logarytmu μ",min:-2,max:2,step:.25,value:0},{label:"Odchylenie logarytmu σ",min:.25,max:1.5,step:.25,value:.75}],([mu,sigma])=>{
    const hi=Math.exp(mu+4*sigma);
    const x=[-hi*.03,0,...Array.from({length:1000},(_,i)=>hi*((i+1)/1000)**3)];
    const erf=z=>{if(z===0)return 0;const s=Math.sign(z),a=Math.abs(z),t=1/(1+.3275911*a);return s*(1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-a*a));};
    return {x,density:v=>v<=0?0:Math.exp(-.5*((Math.log(v)-mu)/sigma)**2)/(v*sigma*Math.sqrt(2*Math.PI)),cdf:v=>v<=0?0:.5*(1+erf((Math.log(v)-mu)/(sigma*Math.SQRT2)))};
  }),

  "rp1_06_cauchy.html":()=>rpContinuousFigure("Rozkład Cauchy'ego",[{label:"Położenie x₀",min:-3,max:3,step:.25,value:0},{label:"Skala γ",min:.25,max:3,step:.25,value:1}],([mu,gamma])=>{
    const x=Array.from({length:1201},(_,i)=>-15+30*i/1200);
    return {x,density:v=>1/(Math.PI*gamma*(1+((v-mu)/gamma)**2)),cdf:v=>.5+Math.atan((v-mu)/gamma)/Math.PI};
  }),

  "rp1_06_student.html":()=>rpContinuousFigure("Rozkład t-Studenta",[{label:"Stopnie swobody ν",options:[1,2,3,4,5,8,10,20,30,50,100].map(value=>({value,label:String(value)})),value:5}],([nu])=>{
    const x=Array.from({length:801},(_,i)=>-12+24*i/800);
    const logC=rpLogGamma((nu+1)/2)-rpLogGamma(nu/2)-.5*Math.log(nu*Math.PI);
    return {x,density:v=>Math.exp(logC-(nu+1)/2*Math.log1p(v*v/nu)),cdf:v=>{if(v===0)return .5;const q=.5*rpBetaI(nu/2,.5,nu/(nu+v*v));return v<0?q:1-q;}};
  }),

  "rp1_06_beta.html":()=>rpContinuousFigure("Rozkład beta",[{label:"Kształt a",min:.25,max:10,step:.25,value:2},{label:"Kształt b",min:.25,max:10,step:.25,value:3}],([a,b])=>{
    const x=[-.1,0,...Array.from({length:601},(_,i)=>(1-Math.cos(Math.PI*i/600))/2),1,1.1];
    const logB=rpLogGamma(a)+rpLogGamma(b)-rpLogGamma(a+b);
    return {x,density:(v,i)=>i<2||i>=x.length-2?0:v===0?(a<1?Infinity:a===1?b:0):v===1?(b<1?Infinity:b===1?a:0):Math.exp((a-1)*Math.log(v)+(b-1)*Math.log1p(-v)-logB),cdf:v=>rpBetaI(a,b,v)};
  }),

  "rp1_06_chi_square.html":()=>rpContinuousFigure("Rozkład chi-kwadrat",[{label:"Stopnie swobody ν",options:[1,2,3,4,5,6,8,10,15,20,30].map(value=>({value,label:String(value)})),value:3}],([nu])=>rpGammaDistribution(nu/2,.5)),

  "rp1_06_gamma.html":()=>rpContinuousFigure("Rozkład gamma",[{label:"Kształt α",min:.25,max:10,step:.25,value:2},{label:"Intensywność λ",min:.25,max:5,step:.25,value:1}],([a,lambda])=>rpGammaDistribution(a,lambda)),

  "rp1_06_normal.html":()=>rpContinuousFigure("Rozkład normalny",[{label:"Średnia μ",min:-3,max:3,step:.25,value:0},{label:"Odchylenie standardowe σ",min:.25,max:2,step:.25,value:1}],([mu,sigma])=>{
    const x=Array.from({length:881},(_,i)=>-11+22*i/880);
    const erf=z=>{if(z===0)return 0;const s=Math.sign(z),a=Math.abs(z),t=1/(1+.3275911*a);return s*(1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-a*a));};
    return {x,density:v=>Math.exp(-.5*((v-mu)/sigma)**2)/(sigma*Math.sqrt(2*Math.PI)),cdf:v=>.5*(1+erf((v-mu)/(sigma*Math.SQRT2)))};
  }),

  "rp1_06_exponential.html":()=>rpContinuousFigure("Rozkład wykładniczy",[{label:"Intensywność λ",min:.25,max:5,step:.25,value:1}],([lambda])=>{
    const x=[-1/lambda,0,...Array.from({length:401},(_,i)=>8*i/(400*lambda))];
    return {x,density:(v,i)=>i<2?0:lambda*Math.exp(-lambda*v),cdf:v=>v<=0?0:-Math.expm1(-lambda*v)};
  }),

  "rp1_06_uniform.html":()=>rpContinuousFigure("Rozkład jednostajny",[{label:"Lewy koniec a",min:-5,max:5,step:.25,value:-1},{label:"Długość b−a",min:.5,max:8,step:.25,value:2}],([a,w])=>{
    const b=a+w,d=w*.25;
    const x=[a-d,a,a,...Array.from({length:99},(_,i)=>a+w*(i+1)/100),b,b,b+d];
    return {x,density:(v,i)=>i>=2&&i<=101?1/w:0,cdf:v=>Math.max(0,Math.min(1,(v-a)/w))};
  }),

  "rp1_06_poisson.html":()=>rpDiscreteFigure("Rozkład Poissona",[{label:"Intensywność λ",min:.25,max:30,step:.25,value:4}],([lambda])=>{
    const x=[],masses=[];let mass=Math.exp(-lambda),sum=0,k=0;
    do {x.push(k);masses.push(mass);sum+=mass;k++;mass*=lambda/k;} while(sum<.999 && k<1000);
    return {x,p:masses};
  }),

  "rp1_06_hypergeometric.html":()=>rpDiscreteFigure("Rozkład hipergeometryczny",[{label:"Liczebność populacji N",options:[20,30,40,50,100].map(value=>({value,label:String(value)})),value:30},{label:"Liczba wyróżnionych K",options:[0,1,2,5,10,15,20].map(value=>({value,label:String(value)})),value:10},{label:"Liczba losowań n",options:[0,1,2,5,10,15,20].map(value=>({value,label:String(value)})),value:10}],([N,K,n])=>{
    const choose=(a,b)=>{if(b<0||b>a)return 0;b=Math.min(b,a-b);let v=1;for(let j=1;j<=b;j++)v*= (a-j+1)/j;return v;};
    const lo=Math.max(0,n+K-N),hi=Math.min(n,K),den=choose(N,n);
    const x=Array.from({length:hi-lo+1},(_,i)=>lo+i);
    return {x,p:x.map(k=>choose(K,k)*choose(N-K,n-k)/den)};
  }),

  "rp1_06_negative_binomial.html":()=>rpDiscreteFigure("Rozkład ujemny dwumianowy",[{label:"Liczba sukcesów r",options:[1,2,3,4,5,10,15,20].map(value=>({value,label:String(value)})),value:3},{label:"Prawdopodobieństwo p",min:.05,max:1,step:.05,value:.5}],([r,p])=>{
    const x=[],masses=[];let mass=p**r,sum=0,k=r;
    do {x.push(k);masses.push(mass);sum+=mass;mass*=k/(k-r+1)*(1-p);k++;} while(sum<.999 && k<10000);
    return {x,p:masses};
  }),

  "rp1_06_geometric.html":()=>rpDiscreteFigure("Rozkład geometryczny",[{label:"Prawdopodobieństwo p",min:.05,max:1,step:.05,value:.3}],([p])=>{
    const n=p===1?1:Math.ceil(Math.log(.001)/Math.log1p(-p));
    const x=Array.from({length:n},(_,i)=>i+1);
    return {x,p:x.map(k=>p*(1-p)**(k-1))};
  }),

  "rp1_06_binomial.html":()=>rpDiscreteFigure("Rozkład dwumianowy",[{label:"Liczba prób n",options:[0,1,2,3,5,10,15,20,30,50].map(value=>({value,label:String(value)})),value:10},{label:"Prawdopodobieństwo p",min:0,max:1,step:.05,value:.5}],([n,p])=>{
    const x=Array.from({length:n+1},(_,k)=>k);let choose=1;
    const masses=x.map(k=>{if(k>0)choose*= (n-k+1)/k;return choose*p**k*(1-p)**(n-k);});
    return {x,p:masses};
  }),

  "rp1_06_bernoulli.html":()=>rpDiscreteFigure("Rozkład Bernoulliego",[{label:"Prawdopodobieństwo p",min:0,max:1,step:.05,value:.5}],([p])=>({x:[0,1],p:[1-p,p]})),

  "rp1_07_convergence.html":()=>{
    const compute=([kind,n])=>{
      const x=[0,1/n,1/n,1], y=kind===1?[Math.sqrt(n),Math.sqrt(n),0,0]:[1,1,0,0];
      const data=kind===2?[{type:"scatter",mode:"lines",x:[0,.5,.5,1],y:[1,1,0,0],name:"X_n"},{type:"scatter",mode:"lines",x:[0,.5,.5,1],y:[0,0,1,1],name:"X"}]:[{type:"scatter",mode:"lines",x,y,name:kind===0?"Profil rozkładu Bernoulliego":"X_n"},{type:"scatter",mode:"lines",x:[0,1],y:[0,0],name:"Granica"}];
      return {data,title:kind===0?"Niezależne próby Bernoulliego<br><sup>P(Xₙ=1)=1/n; brak zbieżności p.n.</sup>":kind===1?"Impuls o zanikającej szerokości<br><sup>Zbieżność p.n., ale E|Xₙ|²=1</sup>":"Ten sam rozkład, różne zmienne<br><sup>P(|Xₙ−X| &gt; 1/2)=1</sup>"};
    };
    const initial=compute([0,5]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:16}},xaxis:{title:{text:"u (jednostajny na [0,1])"},range:[0,1]},yaxis:{title:{text:"Wartość"},rangemode:"tozero"},legend:{orientation:"h",y:-.23},margin:{l:55,r:20,t:70,b:95}},controls:[{label:"Przykład",options:[{"value":0,"label":"Bernoulli"},{"value":1,"label":"Impuls"},{"value":2,"label":"Identyczny rozkład"}],min:0,max:2,step:1,value:0,format:v=>["Bernoulli","Impuls","Identyczny rozkład"][v]},{label:"Indeks n",min:2,max:100,step:1,value:5,enabledWhen:values=>values[0]!==2}],compute};
  },
  "rp1_08_lln.html":()=>{
    const samples=Array.from({length:2000},(_,i)=>{let x=(i+1)>>>0;x=Math.imul(x^(x>>>16),0x45d9f3b);x=Math.imul(x^(x>>>16),0x45d9f3b);return ((x^(x>>>16))>>>0)/4294967296;});
    const compute=([p,n])=>{
      const x=[],y=[],lo=[],hi=[];let sum=0;
      for(let i=1;i<=n;i++){sum+=Number(samples[i-1]<p);x.push(i);y.push(sum/i);const d=Math.sqrt(p*(1-p)/i);lo.push(Math.max(0,p-d));hi.push(Math.min(1,p+d));}
      return {data:[{type:"scatter",mode:"lines",x,y:lo,line:{width:0},showlegend:false},{type:"scatter",mode:"lines",x,y:hi,fill:"tonexty",fillcolor:"rgba(148,163,184,.25)",line:{width:0},name:"± jedno odchylenie standardowe"},{type:"scatter",mode:"lines",x,y,name:"Średnia empiryczna",line:{color:"#2563eb"}},{type:"scatter",mode:"lines",x:[1,n],y:[p,p],name:"Wartość oczekiwana",line:{color:"#dc2626",dash:"dash"}}],title:"Prawo wielkich liczb — średnia = "+y[n-1].toFixed(3)};
    };
    const initial=compute([.5,500]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"Liczba prób"},yaxis:{title:"Średnia",range:[0,1]},margin:{l:55,r:20,t:55,b:55}},controls:[{label:"Prawdopodobieństwo sukcesu",min:.1,max:.9,step:.05,value:.5},{label:"Liczba prób",min:50,max:2000,step:50,value:500}],compute};
  },
  "rp1_09_clt.html":()=>{
    const compute=([family,n])=>{
      let seed=123456789;
      const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const z=[];
      for(let j=0;j<4000;j++){let sum=0;for(let i=0;i<n;i++){const u=uniform();sum+=family===0?Math.sqrt(12)*(u-.5):-Math.log(u)-1;}z.push(sum/Math.sqrt(n));}
      const x=Array.from({length:241},(_,i)=>-5+10*i/240);
      return {data:[{type:"histogram",x:z,histnorm:"probability density",xbins:{start:-5,end:5,size:.25},name:"Symulacja",opacity:.65},{type:"scatter",mode:"lines",x,y:x.map(t=>Math.exp(-t*t/2)/Math.sqrt(2*Math.PI)),name:"N(0,1)",line:{color:"#dc2626",width:3}}],title:"Standaryzowana suma — n = "+n};
    };
    const initial=compute([1,10]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"Standaryzowana suma",range:[-5,5]},yaxis:{title:"Gęstość"},margin:{l:55,r:20,t:55,b:55}},controls:[{label:"Rozkład składników",options:[{"value":0,"label":"Jednostajny"},{"value":1,"label":"Wykładniczy"}],min:0,max:1,step:1,value:1,format:v=>v===0?"jednostajny":"wykładniczy"},{label:"Liczba składników",min:1,max:100,step:1,value:10}],compute};
  },
  "rp1_10_conditional_projection.html":()=>{
    const compute=([m])=>{
      const x=Array.from({length:401},(_,i)=>i/400), f=t=>Math.sin(2*Math.PI*t)+t;
      const means=Array.from({length:m},(_,j)=>m*(Math.cos(2*Math.PI*j/m)-Math.cos(2*Math.PI*(j+1)/m))/(2*Math.PI)+(j+.5)/m);
      const sx=[],sy=[];means.forEach((v,j)=>{sx.push(j/m,(j+1)/m);sy.push(v,v);});
      const error=Math.max(0,5/6-1/Math.PI-means.reduce((a,v)=>a+v*v,0)/m);
      return {data:[{type:"scatter",mode:"lines",x,y:x.map(f),name:"X(u)"},{type:"scatter",mode:"lines",x:sx,y:sy,name:"E(X | G)",line:{width:3}},{type:"scatter",mode:"lines",x,y:x.map(t=>f(t)-means[Math.min(m-1,Math.floor(m*t))]),name:"Reszta ortogonalna",line:{dash:"dot"}}],title:"Rzut warunkowy — norma reszty L² = "+Math.sqrt(error).toFixed(3)};
    };
    const initial=compute([4]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"u",range:[0,1]},yaxis:{title:"Wartość"},margin:{l:55,r:20,t:55,b:55}},controls:[{label:"Liczba części podziału",min:1,max:32,step:1,value:4}],compute};
  },
  "rp1_12_markov.html":()=>{
    const compute=([p,q,a])=>{
      const n=Array.from({length:41},(_,i)=>i), pi=q/(p+q);
      const v=n.map(k=>pi+(a-pi)*Math.pow(1-p-q,k));
      return {data:[{type:"scatter",mode:"lines+markers",x:n,y:v,name:"P(Xₙ=0)"},{type:"scatter",mode:"lines+markers",x:n,y:v.map(t=>1-t),name:"P(Xₙ=1)"},{type:"scatter",mode:"lines",x:n,y:n.map(()=>pi),name:"π₀",line:{dash:"dash"}},{type:"scatter",mode:"lines",x:n,y:n.map(()=>1-pi),name:"π₁",line:{dash:"dash"}}],title:"π = ("+pi.toFixed(3)+", "+(1-pi).toFixed(3)+"); λ₂ = "+(1-p-q).toFixed(2)};
    };
    const initial=compute([.3,.6,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"Krok n",dtick:5},yaxis:{title:"Prawdopodobieństwo",range:[0,1]}},controls:[{label:"P(0 → 1)",min:.05,max:1,step:.05,value:.3},{label:"P(1 → 0)",min:.05,max:1,step:.05,value:.6},{label:"P(X₀=0)",min:0,max:1,step:.05,value:1}],compute};
  },
  "rp1_13_stopping_time.html":()=>{
    const paths=Array.from({length:6},(_,j)=>{let seed=12345+7919*j;const a=[0];for(let i=0;i<80;i++){seed=(Math.imul(1664525,seed)+1013904223)>>>0;a.push(a[i]+(seed<2147483648?-1:1));}return a;});
    const compute=([b,j])=>{
      const a=paths[j-1],hit=a.findIndex(x=>Math.abs(x)>=b),end=hit<0?80:hit,n=a.map((_,i)=>i);
      return {data:[{type:"scatter",mode:"lines",x:n,y:a,name:"Sₙ",line:{color:"#94a3b8"}},{type:"scatter",mode:"lines",x:n,y:n.map(i=>a[Math.min(i,end)]),name:"Sₙ∧τ",line:{width:3,color:"#2563eb"}},...[-b,b].map((v,i)=>({type:"scatter",mode:"lines",x:[0,80],y:[v,v],name:i?"górna bariera":"dolna bariera",line:{dash:"dash",color:"#dc2626"}})),{type:"scatter",mode:"markers",x:hit<0?[]:[hit],y:hit<0?[]:[a[hit]],name:"Pierwsze trafienie",marker:{size:12,color:"#dc2626"}}],title:hit<0?"Brak trafienia do kroku 80":"Czas zatrzymania τ = "+hit};
    };
    const initial=compute([4,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"Krok n",range:[0,80]},yaxis:{title:"Położenie"}},controls:[{label:"Bariera b",min:1,max:15,step:1,value:4},{label:"Trajektoria",options:[{"value":1,"label":"Trajektoria 1"},{"value":2,"label":"Trajektoria 2"},{"value":3,"label":"Trajektoria 3"},{"value":4,"label":"Trajektoria 4"},{"value":5,"label":"Trajektoria 5"},{"value":6,"label":"Trajektoria 6"}],min:1,max:6,step:1,value:1}],compute};
  },
  "rp1_14_martingale_transform.html":()=>{
    const compute=([a,j])=>{
      let seed=12345+7919*(j-1),s=[0],g=[0],h=[0],n=[0];
      for(let k=1;k<=80;k++){
        const stake=1+a*Math.sign(s[k-1]);
        seed=(Math.imul(1664525,seed)+1013904223)>>>0;
        const d=seed<2147483648?-1:1;
        s.push(s[k-1]+d);g.push(g[k-1]+stake*d);h.push(stake);n.push(k);
      }
      return {data:[{type:"scatter",mode:"lines",x:n,y:s,name:"Sₙ"},{type:"scatter",mode:"lines",x:n,y:g,name:"Transformacja"},{type:"scatter",mode:"lines",x:n.slice(1),y:h.slice(1),xaxis:"x2",yaxis:"y2",line:{shape:"hv"},name:"Stawka Hₖ"}],title:"Strategia przewidywalna — a = "+a.toFixed(2)};
    };
    const initial=compute([.5,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y",range:[0,80]},yaxis:{domain:[.38,1],title:"Kapitał"},xaxis2:{anchor:"y2",range:[0,80],title:"Krok"},yaxis2:{domain:[0,.25],range:[0,2.1],title:"Stawka"},margin:{l:55,r:20,t:55,b:55}},controls:[{label:"Siła strategii a",min:0,max:1,step:.1,value:.5},{label:"Trajektoria",options:[{"value":1,"label":"Trajektoria 1"},{"value":2,"label":"Trajektoria 2"},{"value":3,"label":"Trajektoria 3"},{"value":4,"label":"Trajektoria 4"},{"value":5,"label":"Trajektoria 5"},{"value":6,"label":"Trajektoria 6"}],min:1,max:6,step:1,value:1}],compute};
  },

  "rp2_04_poisson.html":()=>{
    const compute=([lambda,j])=>{
      let seed=12345+7919*(j-1),t=0,n=0;
      const x=[0],y=[0];
      while(true){
        seed=(Math.imul(1664525,seed)+1013904223)>>>0;
        t+=-Math.log((seed+.5)/4294967296)/lambda;
        if(t>10)break;
        x.push(t);y.push(++n);
      }
      x.push(10);y.push(n);
      return {data:[{type:"scatter",mode:"lines",x,y,line:{shape:"hv",width:3},name:"Nₜ"},{type:"scatter",mode:"lines",x:[0,10],y:[0,10*lambda],line:{dash:"dash"},name:"E Nₜ = λt"}],title:"Proces Poissona — λ = "+lambda.toFixed(2)};
    };
    const initial=compute([1,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"Czas t",range:[0,10]},yaxis:{title:"Liczba zdarzeń",rangemode:"tozero"}},controls:[{label:"Intensywność λ",min:.25,max:4,step:.25,value:1},{label:"Trajektoria",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Trajektoria "+(i+1)})),min:1,max:6,step:1,value:1}],compute};
  },

  "rp2_05_markov.html":()=>{
    const compute=([alpha,beta,start,j])=>{
      let seed=12345+7919*(j-1),t=0,state=start;
      const x=[0],y=[state],u=Array.from({length:201},(_,i)=>i/20);
      while(true){
        seed=(Math.imul(1664525,seed)+1013904223)>>>0;
        t+=-Math.log((seed+.5)/4294967296)/(state===0?alpha:beta);
        if(t>10)break;
        state=1-state;x.push(t);y.push(state);
      }
      x.push(10);y.push(state);
      const pi=alpha/(alpha+beta),p=u.map(t=>pi+(start-pi)*Math.exp(-(alpha+beta)*t));
      return {data:[{type:"scatter",mode:"lines",x,y,line:{shape:"hv",width:3},name:"Xₜ"},{type:"scatter",mode:"lines",x:u,y:p,xaxis:"x2",yaxis:"y2",name:"P(Xₜ=1)"},{type:"scatter",mode:"lines",x:u,y:p.map(v=>1-v),xaxis:"x2",yaxis:"y2",name:"P(Xₜ=0)"},{type:"scatter",mode:"lines",x:[0,10],y:[pi,pi],xaxis:"x2",yaxis:"y2",line:{dash:"dash"},name:"π₁"}],title:"Model awarii i napraw — π₁ = "+pi.toFixed(3)};
    };
    const initial=compute([2,1,0,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y",range:[0,10]},yaxis:{domain:[.62,1],title:"Stan",tickvals:[0,1],range:[-.15,1.15]},xaxis2:{anchor:"y2",range:[0,10],title:"Czas t"},yaxis2:{domain:[0,.48],title:"Prawdopodobieństwo",range:[0,1]}},controls:[{label:"Awaria α",min:.25,max:4,step:.25,value:2},{label:"Naprawa β",min:.25,max:4,step:.25,value:1},{label:"Stan początkowy",options:[{value:0,label:"Sprawny"},{value:1,label:"Uszkodzony"}],min:0,max:1,step:1,value:0},{label:"Trajektoria",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Trajektoria "+(i+1)})),min:1,max:6,step:1,value:1}],compute};
  },

  "rp2_06_gaussian.html":()=>{
    const compute=([a,j])=>{
      let seed=12345+7919*(j-1);
      const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const normal=()=>Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform());
      const x=Array.from({length:501},(_,i)=>i/50),A=normal(),B=normal(),ou=[normal()],rho=Math.exp(-a/50);
      for(let i=1;i<x.length;i++)ou.push(rho*ou[i-1]+Math.sqrt(-Math.expm1(-2*a/50))*normal());
      const h=Array.from({length:201},(_,i)=>i/100);
      return {data:[{type:"scatter",mode:"lines",x,y:x.map(t=>A*Math.cos(a*t)+B*Math.sin(a*t)),name:"Losowa fala"},{type:"scatter",mode:"lines",x,y:ou,name:"Ornstein–Uhlenbeck"},{type:"scatter",mode:"lines",x:h,y:h.map(t=>Math.cos(a*t)),xaxis:"x2",yaxis:"y2",name:"cos(ah)"},{type:"scatter",mode:"lines",x:h,y:h.map(t=>Math.exp(-a*t)),xaxis:"x2",yaxis:"y2",name:"exp(−ah)"}],title:"Procesy gaussowskie o wariancji 1"};
    };
    const initial=compute([1,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y",title:"Czas t"},yaxis:{domain:[.58,1],title:"Trajektorie"},xaxis2:{anchor:"y2",title:"Odstęp h"},yaxis2:{domain:[0,.4],title:"K(0,h)",range:[-1.05,1.05]}},controls:[{label:"Parametr a (α = ω₀)",min:.25,max:3,step:.25,value:1},{label:"Realizacja",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Realizacja "+(i+1)})),min:1,max:6,step:1,value:1}],compute};
  },

  "rp2_07_wiener.html":()=>{
    const N=16384;
    const compute=([level,position,j])=>{
      let seed=12345+7919*(j-1);
      const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const w=[0];
      for(let i=1;i<=N;i++)w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())/N)*Math.cos(2*Math.PI*uniform()));
      const m=N/2**level,start=Math.round(position*(N-m)),h=m/N;
      const x=Array.from({length:513},(_,i)=>i/512),stride=m/512;
      const full=x.map(t=>w[Math.round(t*N)]),local=x.map((_,i)=>(w[start+i*stride]-w[start])/Math.sqrt(h));
      return {data:[{type:"scatter",mode:"lines",x,y:full,name:"Wₜ"},{type:"scatter",mode:"lines",x:[start/N,(start+m)/N],y:[w[start],w[start+m]],line:{width:5,color:"#dc2626"},name:"Wybrany przedział"},{type:"scatter",mode:"lines",x,y:local,xaxis:"x2",yaxis:"y2",name:"Przeskalowany przyrost"}],title:"Długość przedziału h = "+h.toFixed(5)};
    };
    const initial=compute([2,.4,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y",title:"t"},yaxis:{domain:[.58,1],title:"Wₜ"},xaxis2:{anchor:"y2",title:"u ∈ [0,1]"},yaxis2:{domain:[0,.4],title:"(Wₛ₊ₕᵤ − Wₛ)/√h"}},controls:[{label:"Skala dyadyczna",options:Array.from({length:6},(_,i)=>({value:i,label:"h = 1/"+2**i})),min:0,max:5,step:1,value:2},{label:"Położenie przedziału",min:0,max:1,step:.05,value:.4,enabledWhen:values=>values[0]!==0},{label:"Realizacja",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Realizacja "+(i+1)})),min:1,max:6,step:1,value:1}],compute};
  },

  "rp2_07_wiener_reflection.html":()=>{
    const N=4096,T=2,t=Array.from({length:N+1},(_,i)=>T*i/N),w=[0];
    let seed=8834;
    const uniform=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296;};
    for(let i=1;i<=N;i++)w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())*T/N)*Math.cos(2*Math.PI*uniform()));

    const compute=([a])=>{
      const first=w.findIndex(y=>y>=a);
      let reflectedX=[],reflectedY=[],hitX=[],hitY=[],endsX=[],endsY=[];
      let subtitle="Brak trafienia do T = 2";
      if(first>0){
        const tau=t[first-1]+(t[first]-t[first-1])*(a-w[first-1])/(w[first]-w[first-1]);
        const start=tau===t[first]?first+1:first;
        reflectedX=[tau,...t.slice(start)];
        reflectedY=[a,...w.slice(start).map(y=>2*a-y)];
        hitX=[tau];hitY=[a];endsX=[T,T];endsY=[w[N],2*a-w[N]];
        subtitle="τ ≈ "+tau.toFixed(3)+";   W₂ = "+w[N].toFixed(2)+";   W̃₂ = "+endsY[1].toFixed(2);
      }
      return {title:"Zasada odbicia<br><sup>"+subtitle+"</sup>",data:[
        {type:"scatter",mode:"lines",x:t,y:w,name:"Wₜ (oryginał)",line:{color:"#245ca6",width:2}},
        {type:"scatter",mode:"lines",x:[0,T],y:[a,a],name:"Bariera a",line:{color:"#657284",dash:"dash"}},
        {type:"scatter",mode:"lines",x:reflectedX,y:reflectedY,name:"2a − Wₜ po pierwszym trafieniu",line:{color:"#a44e13",width:2.5}},
        {type:"scatter",mode:"markers",x:hitX,y:hitY,name:"Pierwsze trafienie",showlegend:false,marker:{color:"#202d42",size:9}},
        {type:"scatter",mode:"markers",x:endsX,y:endsY,name:"Punkty końcowe",showlegend:false,cliponaxis:false,marker:{color:["#245ca6","#a44e13"],size:8}}
      ]};
    };
    const initial=compute([.6]);
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      xaxis:{range:[0,T],title:{text:"Czas t",standoff:7},automargin:true},
      yaxis:{title:{text:"Położenie",standoff:7},automargin:true},
      legend:{orientation:"h",y:-.22},margin:{l:60,r:18,t:65,b:105},
      annotations:[{xref:"paper",yref:"paper",x:0,y:1.04,xanchor:"left",showarrow:false,
        text:"Pierwsze trafienie wyznaczone na łamanej.",font:{size:11}}]
    },controls:[{label:"Bariera a",min:.2,max:2,step:.1,value:.6}],compute};
  },
  "rp2_08_brownian.html":()=>{
    const stepsPerUnit=200,maxT=10,paths=new Map();
    const trajectory=j=>{
      if(paths.has(j))return paths.get(j);
      let seed=12345+7919*(j-1);
      const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const normal=()=>Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform());
      const x=[0],y=[0],z=[0];
      // Preserve the order of the three increments used by the existing 2D/3D views.
      for(let i=1;i<=stepsPerUnit*maxT;i++){
        x.push(x[i-1]+normal()/Math.sqrt(stepsPerUnit));
        y.push(y[i-1]+normal()/Math.sqrt(stepsPerUnit));
        z.push(z[i-1]+normal()/Math.sqrt(stepsPerUnit));
      }
      const lo=Math.min(...x),hi=Math.max(...x),pad=Math.max(.15,.06*(hi-lo));
      const path={x,y,z,verticalRange:[lo-pad,hi+pad]};
      paths.set(j,path);return path;
    };
    const compute=([d,T,j])=>{
      const path=trajectory(j),n=Math.round(stepsPerUnit*T);
      const x=path.x.slice(0,n+1),y=path.y.slice(0,n+1),z=path.z.slice(0,n+1);
      let line,end,title,xaxis,yaxis;
      if(d===1){
        const time=x.map((_,i)=>i/stepsPerUnit);
        line={type:"scatter",x:time,y:x,hovertemplate:"t = %{x:.3f}<br>B¹(t) = %{y:.4f}<extra></extra>"};
        end={type:"scatter",x:[time[n]],y:[x[n]]};
        title="Ruch Browna: widok 1D<br><sup>Pierwsza współrzędna · t = "+T.toFixed(2).replace(".",",")+"</sup>";
        xaxis={visible:true,range:[0,maxT],title:{text:"Czas t",standoff:6}};
        yaxis={visible:true,range:path.verticalRange,title:{text:"B¹(t)",standoff:6}};
      }else{
        line=d===3?{type:"scatter3d",x,y,z}:{type:"scatter",x,y};
        end=d===3?{type:"scatter3d",x:[x[n]],y:[y[n]],z:[z[n]]}:{type:"scatter",x:[x[n]],y:[y[n]]};
        title="Ruch Browna — d = "+d+", t = "+T.toFixed(2);
        xaxis=d===3?{visible:false}:{visible:true,scaleanchor:"y",title:{text:"B¹"}};
        yaxis=d===3?{visible:false}:{visible:true,title:{text:"B²"}};
      }
      return {
        data:[{...line,mode:"lines",line:{width:3},name:"Trajektoria"},{...end,mode:"markers",marker:{size:6},name:d===1?"B¹(t)":"Bₜ"}],
        title,layoutPatch:{xaxis,yaxis,meta:{dimension:d,index:n,realization:j}}
      };
    };
    return {layout:{
      title:{y:.91,yref:"container",yanchor:"top"},
      scene:{aspectmode:"data",xaxis:{title:"B¹"},yaxis:{title:"B²"},zaxis:{title:"B³"}},
      legend:{orientation:"h",x:0,y:-.18},margin:{l:55,r:20,t:88,b:92}
    },controls:[
      {label:"Widok",options:[{value:1,label:"1D: czas i B¹(t)"},{value:2,label:"2D"},{value:3,label:"3D"}],value:3},
      {label:"Czas t",min:.1,max:10,step:.1,value:5},
      {label:"Realizacja",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Realizacja "+(i+1)})),value:1}
    ],compute};
  },

  "rp2_10_branching.html":()=>{
    const compute=([p,j])=>{
      let seed=12345+7919*(j-1);
      const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const n=15,x=Array.from({length:n+1},(_,i)=>i),m=2*p,q=p<=.5?1:(1-p)/p;
      const data=[];
      for(let k=0;k<8;k++){
        const y=[1];
        for(let i=1;i<=n;i++){let z=0;for(let l=0;l<y[i-1];l++)if(uniform()<p)z+=2;y.push(z);}
        data.push({type:"scatter",mode:"lines+markers",x,y,name:"Realizacja "+(k+1),marker:{size:4}});
      }
      data.push({type:"scatter",mode:"lines",x,y:x.map(i=>m**i),line:{dash:"dash",width:3},name:"E Zₙ"});
      return {data,title:"Proces rozgałęziający<br><sup>Średnia potomstwa = "+m.toFixed(2)+"<br>Prawdopodobieństwo wymarcia = "+q.toFixed(3)+"</sup>"};
    };
    const initial=compute([.6,1]);
    return {data:initial.data,layout:{title:{text:initial.title,y:.99,yanchor:"top"},xaxis:{title:"Pokolenie n",dtick:1},yaxis:{title:"Liczebność Zₙ",rangemode:"tozero"}},controls:[{label:"Prawdopodobieństwo dwojga potomków p",min:.1,max:.8,step:.05,value:.6},{label:"Zestaw realizacji",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Zestaw "+(i+1)})),min:1,max:6,step:1,value:1}],compute};
  },

  "rp2_13_covariation.html":()=>{
    const N=4096;
    const compute=([level,rho,j])=>{
      let seed=12345+7919*(j-1);
      const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const normal=()=>Math.sqrt(-2*Math.log(uniform())/N)*Math.cos(2*Math.PI*uniform());
      const w=[0],v=[0];
      for(let i=1;i<=N;i++){w.push(w[i-1]+normal());v.push(v[i-1]+normal());}
      const m=2**level,k=N/m,x=[0],q=[0],c=[0];
      for(let i=1;i<=m;i++){const a=w[i*k]-w[(i-1)*k],b=v[i*k]-v[(i-1)*k];x.push(i/m);q.push(q[i-1]+a*a);c.push(c[i-1]+a*(rho*a+Math.sqrt(1-rho*rho)*b));}
      return {data:[{type:"scatter",mode:"lines",x,y:q,line:{shape:"hv"},name:"Suma kwadratów"},{type:"scatter",mode:"lines",x:[0,1],y:[0,1],line:{dash:"dash"},name:"t"},{type:"scatter",mode:"lines",x,y:c,line:{shape:"hv"},name:"Suma iloczynów"},{type:"scatter",mode:"lines",x:[0,1],y:[0,rho],line:{dash:"dash"},name:"ρt"}],title:"Podział dyadyczny: "+m+" przedziałów; ρ = "+rho.toFixed(2)};
    };
    const initial=compute([6,.5,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"Czas t",range:[0,1]},yaxis:{title:"Sumy przyrostów"}},controls:[{label:"Podział dyadyczny",options:Array.from({length:11},(_,i)=>({value:i+2,label:String(2**(i+2))+" przedziałów"})),min:2,max:12,step:1,value:6},{label:"Korelacja ρ",min:-1,max:1,step:.1,value:.5},{label:"Realizacja",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Realizacja "+(i+1)})),min:1,max:6,step:1,value:1}],compute};
  },

  "rp2_14_compensation.html":()=>{
    const compute=([lambda,j])=>{
      let seed=12345+7919*(j-1),t=0,n=0;
      const x=[0],y=[0],mx=[0],my=[0];
      while(true){
        seed=(Math.imul(1664525,seed)+1013904223)>>>0;
        t+=-Math.log((seed+.5)/4294967296)/lambda;
        if(t>10)break;
        mx.push(t,t);my.push(n-lambda*t,n+1-lambda*t);
        n++;x.push(t);y.push(n);
      }
      x.push(10);y.push(n);mx.push(10);my.push(n-10*lambda);
      return {data:[{type:"scatter",mode:"lines",x,y,line:{shape:"hv"},name:"Nₜ"},{type:"scatter",mode:"lines",x:[0,10],y:[0,10*lambda],line:{dash:"dash"},name:"λt"},{type:"scatter",mode:"lines",x:mx,y:my,name:"Mₜ = Nₜ − λt"},{type:"scatter",mode:"lines",x:[0,10],y:[0,0],line:{dash:"dot"},name:"E Mₜ = 0"}],title:"Kompensacja procesu Poissona — λ = "+lambda.toFixed(2)};
    };
    const initial=compute([1,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"Czas t",range:[0,10]},yaxis:{title:"Wartość procesu"}},controls:[{label:"Intensywność λ",min:.25,max:4,step:.25,value:1},{label:"Realizacja",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Realizacja "+(i+1)})),min:1,max:6,step:1,value:1}],compute};
  },
  "rp2_12_brownian_exit.html":()=>{
    const N=4096,T=2,t=Array.from({length:N+1},(_,i)=>T*i/N),w=[0];
    let seed=8834;
    const uniform=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296;};
    for(let i=1;i<=N;i++)w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())*T/N)*Math.cos(2*Math.PI*uniform()));

    const compute=([a,b])=>{
      const first=w.findIndex(y=>y<=-a||y>=b);
      let stopX=t,stopY=w,hitX=[],hitY=[],subtitle="Brak trafienia do T = 2";
      if(first>0){
        const upper=w[first]>=b, level=upper?b:-a;
        const tau=t[first-1]+(t[first]-t[first-1])*(level-w[first-1])/(w[first]-w[first-1]);
        stopX=[...t.slice(0,first),tau];
        stopY=[...w.slice(0,first),level];
        if(tau<T){stopX.push(T);stopY.push(level);}
        hitX=[tau];hitY=[level];
        subtitle=(upper?"Wyjście górą":"Wyjście dołem")+": τ ≈ "+tau.toFixed(3);
      }
      return {title:"Zatrzymanie na dwóch barierach<br><sup>"+subtitle+"</sup>",data:[
        {type:"scatter",mode:"lines",x:t,y:w,name:"Wₜ (bez zatrzymania)",line:{color:"#687889",width:1.5}},
        {type:"scatter",mode:"lines",x:[0,T],y:[-a,-a],name:"Dolna granica −a",line:{color:"#ac5430",dash:"dash"}},
        {type:"scatter",mode:"lines",x:[0,T],y:[b,b],name:"Górna granica b",line:{color:"#166b42",dash:"dash"}},
        {type:"scatter",mode:"lines",x:stopX,y:stopY,name:"Wₜ∧τ (zatrzymany)",line:{color:"#245ca6",width:3}},
        {type:"scatter",mode:"markers",x:hitX,y:hitY,name:"Pierwsze trafienie",showlegend:false,marker:{color:"#245ca6",size:9}}
      ]};
    };
    const initial=compute([1,.6]);
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      xaxis:{range:[0,T],title:{text:"Czas t",standoff:7},automargin:true},
      yaxis:{title:{text:"Położenie",standoff:7},automargin:true},
      legend:{orientation:"h",y:-.22},margin:{l:60,r:18,t:65,b:105},
      annotations:[{xref:"paper",yref:"paper",x:0,y:1.04,xanchor:"left",showarrow:false,
        text:"Czas trafienia przybliżony z łamanej.",font:{size:11}}]
    },controls:[
      {label:"Dolna granica: a",min:.2,max:2,step:.1,value:1},
      {label:"Górna granica: b",min:.2,max:2,step:.1,value:.6}
    ],compute};
  },
  "rp3_02_ito_left_sums.html":()=>{
    const N=4096,t=Array.from({length:N+1},(_,i)=>i/N),w=[0],area=[0];
    let seed=12345;
    const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
    for(let i=1;i<=N;i++){
      w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())/N)*Math.cos(2*Math.PI*uniform()));
      area.push(area[i-1]+(w[i-1]+w[i])/(2*N));
    }
    const h=w.map(x=>x*x);
    const reference=w.map((x,i)=>x*x*x/3-area[i]);
    const compute=([n])=>{
      const stride=N/n, grid=Array.from({length:n+1},(_,k)=>k/n);
      const left=grid.map((_,k)=>h[Math.min(k,n-1)*stride]);
      const sum=[0];
      let finished=0;
      for(let i=1;i<=N;i++){
        const start=Math.floor((i-1)/stride)*stride;
        sum.push(finished+h[start]*(w[i]-w[start]));
        if(i%stride===0)finished=sum[i];
      }
      const error=Math.abs(sum[N]-reference[N]);
      const axes={xaxis:"x2",yaxis:"y2"};
      return {title:"Lewostronne sumy Itô<br><sup>t = 1: |suma − odniesienie| = "+error.toPrecision(3)+"</sup>",data:[
        {type:"scatter",mode:"lines",x:t,y:h,name:"Wₜ²",line:{color:"#687889",width:1.5}},
        {type:"scatter",mode:"lines",x:grid,y:left,name:"Lewy koniec: Wₜₖ²",line:{color:"#a44e13",shape:"hv",width:2.5}},
        {type:"scatter",mode:"lines",x:t,y:sum,...axes,name:"Suma Itô dla podziału",line:{color:"#245ca6",width:2.5}},
        {type:"scatter",mode:"lines",x:t,y:reference,...axes,name:"Odniesienie: Wₜ³/3 − ∫₀ᵗ Wₛ ds",line:{color:"#166b42",dash:"dash"}}
      ]};
    };
    const initial=compute([16]);
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      xaxis:{anchor:"y",range:[0,1],showticklabels:false},
      yaxis:{domain:[.57,1],title:{text:"Funkcja podcałkowa",standoff:7},automargin:true},
      xaxis2:{anchor:"y2",range:[0,1],title:{text:"Czas t",standoff:7},automargin:true},
      yaxis2:{domain:[0,.44],title:{text:"Całka Itô",standoff:7},automargin:true},
      legend:{orientation:"h",y:-.26},margin:{l:65,r:18,t:65,b:105},
      annotations:[{xref:"paper",yref:"paper",x:0,y:.50,xanchor:"left",showarrow:false,
        text:"Odniesienie liczone numerycznie.",font:{size:11}}]
    },controls:[
      {label:"Podział dyadyczny",options:Array.from({length:11},(_,i)=>({value:2**(i+2),label:String(2**(i+2))+" przedziałów"})),value:16}
    ],compute};
  },
  "rp3_03_ito_quadratic_variation.html":()=>{
    const N=4096,t=Array.from({length:N+1},(_,i)=>i/N),w=[0];
    let seed=12345;
    const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
    for(let i=1;i<=N;i++)w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())/N)*Math.cos(2*Math.PI*uniform()));

    const compute=([mu,sigma,n])=>{
      const x=t.map((v,i)=>mu*v+sigma*w[i]);
      const grid=Array.from({length:n+1},(_,i)=>i/n);
      const stride=N/n, qv=[0], zeroDrift=[0];
      for(let j=1;j<=n;j++){
        const dW=w[j*stride]-w[(j-1)*stride], dM=sigma*dW, dX=mu/n+dM;
        qv.push(qv[j-1]+dX*dX);
        zeroDrift.push(zeroDrift[j-1]+dM*dM);
      }
      const limit=sigma*sigma;
      const title="Wariacja kwadratowa procesu Itô<br><sup>W chwili t = 1: suma = "+qv[n].toFixed(4)+", granica = "+limit.toFixed(4)+"</sup>";
      const axes={xaxis:"x2",yaxis:"y2"};
      return {title,data:[
        {type:"scatter",mode:"lines",x:t,y:x,name:"Xₜ = μt + σWₜ",line:{color:"#245ca6"}},
        {type:"scatter",mode:"lines",x:grid,y:qv,...axes,name:"Suma dla X",line:{color:"#245ca6",shape:"hv",width:3}},
        {type:"scatter",mode:"lines",x:grid,y:zeroDrift,...axes,name:"Ta sama realizacja, μ = 0",visible:mu!==0,line:{color:"#a44e13",shape:"hv",dash:"dot"}},
        {type:"scatter",mode:"lines",x:[0,1],y:[0,limit],...axes,name:"Granica σ²t",line:{color:"#166b42",dash:"dash"}}
      ]};
    };
    const initial=compute([1,1,16]);
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      xaxis:{anchor:"y",range:[0,1],showticklabels:false},
      yaxis:{domain:[.57,1],title:{text:"Xₜ",standoff:7},automargin:true},
      xaxis2:{anchor:"y2",range:[0,1],title:{text:"Czas t",standoff:7},automargin:true},
      yaxis2:{domain:[0,.44],title:{text:"Σ (ΔX)²",standoff:7},rangemode:"tozero",automargin:true},
      legend:{orientation:"h",y:-.26},margin:{l:65,r:18,t:65,b:105},
      annotations:[{xref:"paper",yref:"paper",x:0,y:.50,xanchor:"left",showarrow:false,
        text:"Ta sama realizacja procesu Wienera.",font:{size:11}}]
    },controls:[
      {label:"Dryf μ",min:-2,max:2,step:.25,value:1},
      {label:"Dyfuzja σ",min:0,max:2,step:.25,value:1},
      {label:"Podział dyadyczny",options:Array.from({length:11},(_,i)=>({value:2**(i+2),label:String(2**(i+2))+" przedziałów"})),value:16}
    ],compute};
  },
  "rp3_ito_stratonovich.html":()=>{
    const N=4096,w=[0];
    let seed=12345;
    const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
    for(let i=1;i<=N;i++)w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())/N)*Math.cos(2*Math.PI*uniform()));
    const compute=([level])=>{
      const m=2**level,k=N/m,t=[0],a=[0],b=[0],q=[0];
      for(let i=1;i<=m;i++){
        const u=w[(i-1)*k],v=w[i*k],d=v-u;
        t.push(i/m);a.push(a[i-1]+u*d);b.push(b[i-1]+(u+v)*d/2);q.push(q[i-1]+d*d/2);
      }
      const x=Array.from({length:N+1},(_,i)=>i/N);
      return {data:[
        {type:"scatter",mode:"lines",x,y:w,name:"Wₜ"},
        {type:"scatter",mode:"lines",x:t,y:a,xaxis:"x2",yaxis:"y2",name:"Suma Itô",line:{shape:"hv"}},
        {type:"scatter",mode:"lines",x:t,y:b,xaxis:"x2",yaxis:"y2",name:"Suma symetryczna",line:{shape:"hv"}},
        {type:"scatter",mode:"lines",x,y:w.map((v,i)=>(v*v-x[i])/2),xaxis:"x2",yaxis:"y2",name:"Całka Itô",line:{dash:"dash"}},
        {type:"scatter",mode:"lines",x,y:w.map(v=>v*v/2),xaxis:"x2",yaxis:"y2",name:"Całka Stratonovicha",line:{dash:"dash"}},
        {type:"scatter",mode:"lines",x:t,y:q,xaxis:"x3",yaxis:"y3",name:"Różnica sum",line:{shape:"hv"}},
        {type:"scatter",mode:"lines",x:[0,1],y:[0,.5],xaxis:"x3",yaxis:"y3",name:"t/2",line:{dash:"dash"}}
      ],title:"Itô i Stratonovich<br><sup>Przedziały: "+m+" · różnica sum w t = 1: "+q[m].toFixed(4)+"</sup>"};
    };
    const initial=compute([6]);
    return {data:initial.data,layout:{title:{text:initial.title,y:.99,yanchor:"top"},height:720,xaxis:{anchor:"y",range:[0,1]},yaxis:{domain:[.74,1],title:"Wₜ"},xaxis2:{anchor:"y2",range:[0,1]},yaxis2:{domain:[.35,.66],title:"Całki"},xaxis3:{anchor:"y3",range:[0,1],title:"Czas t"},yaxis3:{domain:[0,.26],title:"Różnica"},legend:{orientation:"h"},margin:{l:65,r:20,t:65,b:100}},controls:[{label:"Podział dyadyczny",options:Array.from({length:11},(_,i)=>({value:i+2,label:String(2**(i+2))+" przedziałów"})),min:2,max:12,step:1,value:6}],compute};
  },
  "rp3_05_geometric_brownian.html":()=>{
    const N=1024,x=Array.from({length:N+1},(_,i)=>i/N);
    const compute=([mu,sigma,x0,realization])=>{
      let seed=12345+7919*(realization-1);
      const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const w=[0];
      for(let i=1;i<=N;i++)w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())/N)*Math.cos(2*Math.PI*uniform()));
      const y=x.map((v,i)=>x0*Math.exp((mu-sigma*sigma/2)*v+sigma*w[i]));
      return {data:[
        {type:"scatter",mode:"lines",x,y:w,name:"Wₜ"},
        {type:"scatter",mode:"lines",x,y,xaxis:"x2",yaxis:"y2",name:"Xₜ"},
        {type:"scatter",mode:"lines",x,y:x.map(v=>x0*Math.exp(mu*v)),xaxis:"x2",yaxis:"y2",name:"E Xₜ",line:{dash:"dash"}}
      ],title:"Geometryczny ruch Browna — X₁ = "+y[N].toFixed(3)};
    };
    const initial=compute([.5,.8,1,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y",range:[0,1]},yaxis:{domain:[.65,1],title:"Wₜ"},xaxis2:{anchor:"y2",range:[0,1],title:"Czas t"},yaxis2:{domain:[0,.48],title:"Xₜ",rangemode:"tozero"}},controls:[{label:"Dryf μ",min:-1,max:1,step:.1,value:.5},{label:"Dyfuzja σ",min:0,max:1.5,step:.1,value:.8},{label:"Wartość początkowa",min:.5,max:3,step:.1,value:1},{label:"Realizacja",options:Array.from({length:6},(_,i)=>({value:i+1,label:"Realizacja "+(i+1)})),min:1,max:6,step:1,value:1}],compute};
  },
  "rp3_07_feynman_kac.html":()=>{
    let seed=12345;
    const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
    const z=Array.from({length:4096},()=>Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform()));
    const x=Array.from({length:241},(_,i)=>-Math.PI+2*Math.PI*i/240);
    const compute=([h,n])=>{
      let a=0,b=0;
      for(let i=0;i<n;i++){a+=Math.cos(Math.sqrt(h)*z[i]);b+=Math.sin(Math.sqrt(h)*z[i]);}
      a/=n;b/=n;
      const exact=x.map(v=>Math.exp(-h/2)*Math.cos(v)),mc=x.map(v=>a*Math.cos(v)-b*Math.sin(v));
      return {data:[{type:"scatter",mode:"lines",x,y:exact,name:"Rozwiązanie dokładne"},{type:"scatter",mode:"lines",x,y:mc,name:"Monte Carlo",line:{dash:"dash"}},{type:"scatter",mode:"lines",x,y:mc.map((v,i)=>Math.abs(v-exact[i])),xaxis:"x2",yaxis:"y2",name:"Błąd bezwzględny"}],title:"Feynman–Kac — maksymalny błąd: "+Math.hypot(a-Math.exp(-h/2),b).toFixed(5)};
    };
    const initial=compute([1,128]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y"},yaxis:{domain:[.48,1],title:"u(t,x)"},xaxis2:{anchor:"y2",title:"x"},yaxis2:{domain:[0,.32],title:"Błąd bezwzględny",rangemode:"tozero"}},controls:[{label:"Czas T−t",min:0,max:4,step:.1,value:1},{label:"Liczba prób",options:[16,32,64,128,256,512,1024,2048,4096].map(value=>({value,label:String(value)})),value:128,enabledWhen:values=>values[0]>0}],compute};
  },
  "rp3_09_cameron_martin.html":()=>{
    const N=4096,t=Array.from({length:N+1},(_,i)=>i/N),w=[0];let seed=12345;
    const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
    for(let i=1;i<=N;i++)w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())/N)*Math.cos(2*Math.PI*uniform()));
    const levels=Array.from({length:12},(_,i)=>i+1);
    const compute=([alpha,level])=>{
      const h=t.map(s=>s**alpha);
      const energy=n=>{const m=2**n;let e=0;for(let j=0;j<m;j++)e+=m*(((j+1)/m)**alpha-(j/m)**alpha)**2;return e;};
      const e=levels.map(energy),finite=alpha>.5;
      const data=[{type:"scatter",mode:"lines",x:t,y:w,name:"w"},{type:"scatter",mode:"lines",x:t,y:w.map((v,i)=>v+h[i]),name:"w+h"},{type:"scatter",mode:"lines",x:t,y:h,name:"h",line:{dash:"dot"}},{type:"scatter",mode:"lines+markers",x:levels,y:e,xaxis:"x2",yaxis:"y2",name:"Energia dyskretna"},{type:"scatter",mode:"markers",x:[level],y:[e[level-1]],xaxis:"x2",yaxis:"y2",name:"Wybrany podział",marker:{size:12}}];
      if(finite)data.push({type:"scatter",mode:"lines",x:levels,y:levels.map(()=>alpha*alpha/(2*alpha-1)),xaxis:"x2",yaxis:"y2",name:"Energia graniczna",line:{dash:"dash"}});
      return {data,title:(finite?"Miary równoważne":"Miary wzajemnie singularne")+" — Eₙ = "+e[level-1].toFixed(3)};
    };
    const initial=compute([.75,6]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y",range:[0,1],title:"t"},yaxis:{domain:[.55,1],title:"Trajektorie"},xaxis2:{anchor:"y2",title:"Poziom dyadyczny n",dtick:1},yaxis2:{domain:[0,.35],title:"Energia",type:"log"}},controls:[{label:"Wykładnik α",min:.25,max:1.5,step:.05,value:.75},{label:"Podział dyadyczny",options:levels.map(value=>({value,label:String(2**value)+" przedziałów"})),min:1,max:12,step:1,value:6}],compute};
  },
  "rp3_16_wick_rotation.html":()=>{
    const t=Array.from({length:501},(_,i)=>6*i/500);
    const compute=([degrees,E])=>{
      const theta=degrees*Math.PI/180,c=degrees===90?0:Math.cos(theta),s=Math.sin(theta);
      const mod=t.map(q=>Math.exp(-E*q*c)),re=t.map((q,i)=>mod[i]*Math.cos(E*q*s)),im=t.map((q,i)=>-mod[i]*Math.sin(E*q*s));
      return {data:[{type:"scatter",mode:"lines",x:t,y:re,name:"Część rzeczywista"},{type:"scatter",mode:"lines",x:t,y:im,name:"Część urojona"},{type:"scatter",mode:"lines",x:t,y:mod,name:"Moduł",line:{dash:"dash"}},{type:"scatter",mode:"lines",x:re,y:im,xaxis:"x2",yaxis:"y2",name:"Krzywa na płaszczyźnie zespolonej"},{type:"scatter",mode:"markers",x:[1,re[500]],y:[0,im[500]],xaxis:"x2",yaxis:"y2",name:"Początek i koniec"}],title:"Obrót czasu: "+degrees+"°; E = "+E.toFixed(2)};
    };
    const initial=compute([0,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y",domain:[0,.48],title:"Czas t"},yaxis:{range:[-1.1,1.1]},xaxis2:{anchor:"y2",domain:[.58,1],range:[-1.1,1.1],title:"Re"},yaxis2:{anchor:"x2",range:[-1.1,1.1],title:"Im",scaleanchor:"x2",scaleratio:1}},controls:[{label:"Kąt obrotu (°)",min:0,max:90,step:5,value:0},{label:"Energia E",min:.25,max:3,step:.25,value:1}],compute};
  },
  "rp3_15_wiener_functionals.html":()=>{
    const N=600,t=Array.from({length:N+1},(_,i)=>i/N);
    const compute=([seedValue,kind])=>{
      let seed=Number(seedValue)>>>0;const u=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const w=[0],m=[0],a=[0],l=[0];for(let i=1;i<=N;i++){const p=w[i-1],q=p+Math.sqrt(-2*Math.log(u())/N)*Math.cos(2*Math.PI*u());w.push(q);m.push(Math.max(m[i-1],q));a.push(a[i-1]+(p+q)/(2*N));const fraction=p>=0&&q>=0?1:p<=0&&q<=0?0:p>0?p/(p-q):q/(q-p);l.push(l[i-1]+fraction/N);}
      const k=Number(kind),values=[m,a,l][k],names=["Maksimum bieżące","Całka po trajektorii","Czas przebywania powyżej zera"];
      return {data:[{type:"scatter",mode:"lines",x:t,y:w,name:"Wₜ"},{type:"scatter",mode:"lines",x:t,y:values,name:names[k],xaxis:"x2",yaxis:"y2"}],title:(k===2?"Czas powyżej zera":names[k])+"<br><sup>Wartość końcowa ≈ "+values[N].toFixed(4)+"</sup>"};
    };
    const initial=compute([1,0]);
    return {data:initial.data,layout:{title:{text:initial.title,y:.99,yanchor:"top"},xaxis:{anchor:"y"},yaxis:{domain:[.5,1],title:"Wₜ"},xaxis2:{anchor:"y2",title:"Czas t"},yaxis2:{domain:[0,.34],title:"Funkcjonał"}},controls:[{label:"Realizacja",min:1,max:10,step:1,value:1,options:Array.from({length:10},(_,i)=>({value:i+1,label:String(i+1)}))},{label:"Funkcjonał",min:0,max:2,step:1,value:0,options:[{value:0,label:"Maksimum"},{value:1,label:"Całka"},{value:2,label:"Czas przebywania"}]}],compute};
  },
  "rp3_13_jump_ou.html":()=>{
    const T=8,N=800,t=Array.from({length:N+1},(_,i)=>T*i/N);
    const compute=([a,lambda,b])=>{
      let seed=314159;const u=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const events=[];let s=0;while((s+=-Math.log(u())/lambda)<T)events.push([s,u()<.5?-b:b]);
      const x=[0],y=[1];let last=0,v=1,j=0;
      for(let i=1;i<=N;i++){while(j<events.length&&events[j][0]<=t[i]){const [q,z]=events[j++];v*=Math.exp(-a*(q-last));x.push(q,q);y.push(v,v+z);v+=z;last=q;}v*=Math.exp(-a*(t[i]-last));last=t[i];x.push(last);y.push(v);}
      const limit=lambda*b*b/(2*a);
      return {data:[{type:"scatter",mode:"lines",x,y,name:"Xₜ"},{type:"scatter",mode:"lines",x:t,y:t.map(q=>Math.exp(-a*q)),name:"Średnia",line:{dash:"dash"}},{type:"scatter",mode:"lines",x:t,y:t.map(q=>limit*(-Math.expm1(-2*a*q))),xaxis:"x2",yaxis:"y2",name:"Wariancja teoretyczna"},{type:"scatter",mode:"lines",x:t,y:t.map(()=>limit),xaxis:"x2",yaxis:"y2",name:"Granica wariancji",line:{dash:"dash"}}],title:"Skokowy proces OU<br><sup>Granica wariancji: "+limit.toFixed(3)+"</sup>"};
    };
    const initial=compute([1,3,1]);
    return {data:initial.data,layout:{title:{text:initial.title,y:.99,yanchor:"top"},xaxis:{anchor:"y",range:[0,T]},yaxis:{domain:[.5,1],title:"Xₜ"},xaxis2:{anchor:"y2",range:[0,T],title:"Czas t"},yaxis2:{domain:[0,.34],title:"Wariancja",rangemode:"tozero"}},controls:[{label:"Powrót do średniej a",min:.25,max:3,step:.25,value:1},{label:"Intensywność λ",min:1,max:10,step:1,value:3},{label:"Wielkość skoku b",min:.25,max:2,step:.25,value:1}],compute};
  },
  "rp3_12_jump_ito.html":()=>{
    const grid=Array.from({length:401},(_,i)=>-4+8*i/400);
    const compute=([kind,x,z])=>{
      const k=Number(kind),f=[v=>v*v,v=>Math.sin(v),v=>Math.exp(v)][k],df=[v=>2*v,v=>Math.cos(v),v=>Math.exp(v)][k];
      const q=x+z,a=f(x),b=a+df(x)*z,c=f(q),lo=Math.min(x,q)-.5,hi=Math.max(x,q)+.5;
      return {data:[{type:"scatter",mode:"lines",x:grid,y:grid.map(f),name:"f"},{type:"scatter",mode:"lines",x:[lo,hi],y:[a+df(x)*(lo-x),a+df(x)*(hi-x)],name:"Styczna",line:{dash:"dash"}},{type:"scatter",mode:"lines+markers",x:[x,q],y:[a,c],name:"Zmiana rzeczywista",line:{dash:"dot"}},{type:"scatter",mode:"lines+markers",x:[q,q],y:[b,c],name:"Poprawka skokowa",line:{width:5}}],title:"R = "+(c-b).toFixed(4)+"; Δf = "+(c-a).toFixed(4)+"; f′(x)z = "+(b-a).toFixed(4)};
    };
    const initial=compute([0,.5,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"Argument",range:[-4,4]},yaxis:{title:"Wartość funkcji"}},controls:[{label:"Funkcja",options:[{value:0,label:"Kwadratowa"},{value:1,label:"Sinus"},{value:2,label:"Wykładnicza"}],min:0,max:2,step:1,value:0},{label:"Punkt x",min:-2,max:2,step:.1,value:.5},{label:"Skok z",min:-2,max:2,step:.1,value:1}],compute};
  },
  "rp3_11_poisson_measure.html":()=>{
    const compute=([lambda,b])=>{
      let seed=24680;const u=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const times=[],sizes=[],x=[0],y=[0],m=[0];let s=0,total=0;
      while((s+=-Math.log(u())/lambda)<1){const z=-b*Math.log(u());times.push(s);sizes.push(z);x.push(s,s);y.push(total,total+z);m.push(total-lambda*b*s,total+z-lambda*b*s);total+=z;}
      x.push(1);y.push(total);m.push(total-lambda*b);
      return {data:[{type:"scatter",mode:"lines",x,y,name:"Suma skoków"},{type:"scatter",mode:"lines",x,y:m,name:"Całka skompensowana"},{type:"scatter",mode:"markers",x:times,y:sizes,xaxis:"x2",yaxis:"y2",name:"Atomy miary skoków",marker:{size:9}}],title:"Liczba skoków: "+times.length+"; kompensator w t=1: "+(lambda*b).toFixed(2)};
    };
    const initial=compute([6,1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{anchor:"y",range:[0,1]},yaxis:{domain:[.5,1],title:"Wartość procesu"},xaxis2:{anchor:"y2",range:[0,1],title:"Czas t"},yaxis2:{domain:[0,.34],title:"Wielkość skoku",rangemode:"tozero"}},controls:[{label:"Intensywność λ",min:1,max:20,step:1,value:6},{label:"Średnia wielkość skoku b",min:.25,max:2,step:.25,value:1}],compute};
  },
  "rp3_10_levy.html":()=>{
    const N=512,t=Array.from({length:N+1},(_,i)=>i/N);
    const compute=([kind,intensity,scale,realization])=>{
      let seed=12345+7919*(realization-1);
      const u=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
      const normal=()=>Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u());
      const gamma=a=>{if(a<1)return gamma(a+1)*u()**(1/a);const d=a-1/3,c=1/Math.sqrt(9*d);for(;;){const z=normal(),v=(1+c*z)**3;if(v<=0)continue;const q=u();if(Math.log(q)<.5*z*z+d*(1-v+Math.log(v)))return d*v;}};
      const k=Number(kind),x=k===1?[0]:t,y=[0];let jumps=0;
      if(k===1){let s=0;while((s+=-Math.log(u())/intensity)<1){x.push(s);y.push(y[y.length-1]-scale*Math.log(u()));jumps++;}x.push(1);y.push(y[y.length-1]);}
      else for(let i=1;i<=N;i++)y.push(y[i-1]+(k===0?scale*normal()/Math.sqrt(N):scale*gamma(intensity/N)));
      const names=["Ruch Browna (interpolacja)","Złożony proces Poissona","Proces gamma (obserwacje na siatce)"];
      return {layoutPatch:{yaxis:{title:"Xₜ",...(k===0?{range:[-7,7],autorange:false}:{autorange:true,rangemode:"tozero"})}},data:[{type:"scatter",mode:"lines",x,y,name:names[k],line:{shape:k===0?"linear":"hv"}}],title:(k===2?"Proces gamma":names[k])+(k===0?"<br><sup>σ = "+scale.toFixed(2)+" · bez intensywności</sup>":k===1?"<br><sup>Liczba skoków: "+jumps+"</sup>":"<br><sup>Obserwacje na siatce</sup>")};
    };
    const initial=compute([0,4,1,1]);
    return {data:initial.data,layout:{title:{text:initial.title,y:.99,yanchor:"top"},xaxis:{title:"Czas t",range:[0,1]},yaxis:{title:"Xₜ",rangemode:"tozero"}},controls:[{label:"Proces",options:[{value:0,label:"Ruch Browna"},{value:1,label:"Złożony proces Poissona"},{value:2,label:"Proces gamma"}],min:0,max:2,step:1,value:0},{label:"Intensywność / parametr kształtu na jednostkę czasu (procesy skokowe)",enabledWhen:values=>values[0]!==0,min:1,max:12,step:1,value:4},{label:"Skala",min:.25,max:2,step:.25,value:1},{label:"Realizacja",options:Array.from({length:10},(_,i)=>({value:i+1,label:String(i+1)})),value:1}],compute};
  },
  "rp3_08_girsanov.html":()=>{
    const x=Array.from({length:801},(_,i)=>-12+24*i/800);
    const compute=([c,t])=>{
      const density=(v,m)=>Math.exp(-((v-m)**2)/(2*t))/Math.sqrt(2*Math.PI*t);
      const p=x.map(v=>density(v,0)),q=x.map(v=>density(v,-c*t));
      return {data:[
        {type:"scatter",mode:"lines",x,y:p,name:"P: N(0,t)",line:{width:3}},
        {type:"scatter",mode:"lines",x,y:q,name:"Q: N(−ct,t)",line:{width:3,dash:"dash"}}
      ],title:"Wₜ pod dwiema miarami<br><sup>E_Q Wₜ = "+(-c*t).toFixed(2)+" · wariancja = "+t.toFixed(2)+"</sup>"};
    };
    const initial=compute([1,1]);
    return {data:initial.data,layout:{title:{text:initial.title,y:.99,yanchor:"top"},xaxis:{title:"Wartość Wₜ",range:[-12,12]},yaxis:{title:"Gęstość rozkładu",rangemode:"tozero"}},controls:[{label:"Parametr zmiany miary c",min:-2,max:2,step:.1,value:1},{label:"Czas t",min:.25,max:3,step:.25,value:1}],compute};
  },
  "rp4_09_normal_test_power.html":()=>{
    const critical={0.01:2.3263478740408408,0.05:1.6448536269514722,0.1:1.2815515655446004};
    const phi=x=>Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);
    const grid=(a,b,n)=>Array.from({length:n+1},(_,i)=>i===n?b:a+(b-a)*i/n);
    // Stable normal tail for x>=0: integrate directly up to 12, where the omitted mass is negligible.
    const positiveTail=x=>{
      if(x===0)return .5;
      if(x>=12)return 0;
      const n=1024,h=(12-x)/n;
      let y=phi(x)+phi(12);
      for(let j=1;j<n;j++)y+=(j%2?4:2)*phi(x+j*h);
      return y*h/3;
    };
    const compute=([effect,n,alpha])=>{
      const threshold=critical[alpha],mean=Math.sqrt(n)*effect,z=threshold-mean;
      // In RP4-09 beta(mu) denotes power, not the type-II error.
      const small=effect===0?alpha:positiveTail(Math.abs(z));
      const power=z>=0?small:1-small, miss=z>=0?1-small:small;
      const left=-4,right=Math.max(4,mean+4);
      const full=grid(left,right,420),alphaX=grid(threshold,right,160),missX=grid(left,threshold,160);
      const pct=p=>(100*p).toFixed(2)+"%";
      return {title:"Moc jednostronnego testu normalnego<br><sup>α = "+pct(alpha)+" · moc = "+pct(power)+" · błąd II = "+pct(miss)+"</sup>",
        data:[
          {type:"scatter",mode:"lines",x:alphaX,y:alphaX.map(phi),name:"Błąd I przy μ₀: α",fill:"tozeroy",fillcolor:"rgba(36,92,166,.26)",line:{width:0},hoverinfo:"skip"},
          {type:"scatter",mode:"lines",x:missX,y:missX.map(q=>phi(q-mean)),name:"Błąd II przy μ: 1 − β(μ)",fill:"tozeroy",fillcolor:"rgba(185,91,36,.28)",line:{width:0},hoverinfo:"skip"},
          {type:"scatter",mode:"lines",x:full,y:full.map(phi),name:"Granica H₀: N(0,1)",line:{color:"#245ca6",width:2.5}},
          {type:"scatter",mode:"lines",x:full,y:full.map(q=>phi(q-mean)),name:"Wybrana μ: N(√n δ/σ,1)",line:{color:"#a44e13",width:2.5,dash:"dash"}}
        ],layoutPatch:{
          meta:{alpha,power,miss},
          xaxis:{range:[left,right],title:{text:"Z = √n (X̄ − μ₀)/σ",standoff:7},automargin:true},
          shapes:[{type:"line",xref:"x",yref:"paper",x0:threshold,x1:threshold,y0:0,y1:1,line:{color:"#495582",dash:"dot",width:1.5}}],
          annotations:[{xref:"x",yref:"paper",x:threshold,y:1.04,showarrow:false,text:"próg odrzucenia",font:{size:11}}]
        }};
    };
    const initial=compute([.3,25,.05]);
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      yaxis:{range:[0,.425],title:{text:"Gęstość statystyki",standoff:7},automargin:true},
      legend:{orientation:"h",y:-.22},margin:{l:65,r:18,t:65,b:105}
    },controls:[
      {label:"Efekt δ/σ",min:0,max:1,step:.05,value:.3},
      {label:"Liczebność próby n",options:[10,25,50,68,69,100,200].map(value=>({value,label:String(value)})),value:25},
      {label:"Poziom α",options:[.01,.05,.1].map(value=>({value,label:String(value*100)+"%"})),value:.05}
    ],compute};
  },
  "rp4_31_ab_peeking.html":()=>{
    const n=32768, batches=16, alpha=.05, critical=1.959963984540054;
    const schedules=[1,2,4,8,16], counts=Array(schedules.length).fill(0);
    const draws=new Float64Array(batches), criticalSum=Array.from({length:batches},(_,k)=>critical*Math.sqrt(k+1));
    let state=2026;
    const uniform=()=>{
      state^=state<<13;state^=state>>>17;state^=state<<5;
      return ((state>>>0)+.5)/4294967296;
    };
    for(let i=0;i<n;i++){
      let total=0;
      // Under H₀ each standardized batch difference is independently N(0,1).
      // Cumulating the same increments makes consecutive looks correlated.
      for(let j=0;j<batches;j+=2){
        const r=Math.sqrt(-2*Math.log(uniform())), a=2*Math.PI*uniform();
        total+=r*Math.cos(a);draws[j]=total;
        total+=r*Math.sin(a);draws[j+1]=total;
      }
      for(let j=0;j<schedules.length;j++){
        const step=batches/schedules[j];
        for(let k=step-1;k<batches;k+=step){
          if(Math.abs(draws[k])>criticalSum[k]){counts[j]++;break;}
        }
      }
    }
    const format=v=>(100*v).toFixed(1).replace(".",",")+"%";
    const x=[0,1], label=["Tylko na końcu","Podgląd i stop"];
    const compute=([looks])=>{
      const end=counts[0], peek=counts[schedules.indexOf(looks)], excess=peek-end;
      return {
        title:"Fałszywe alarmy w teście A/B<br><sup>Brak efektu · 32 768 symulacji"+
          "<br>Na końcu: "+format(end/n)+" · z podglądem: "+format(peek/n)+
          "<br>Różnica: "+(100*excess/n).toFixed(1).replace(".",",")+" p.p.</sup>",
        data:[
          {type:"bar",x,y:[end/n,end/n],customdata:[end,end],name:"Odrzucone także na końcu",
           marker:{color:"#245ca6"},hovertemplate:"%{customdata} z 32 768<br>%{y:.2%}<extra>Odrzucone także na końcu</extra>"},
          {type:"bar",x,y:[0,excess/n],customdata:[0,excess],name:"Dodatkowe przez podgląd",
           marker:{color:"#ac4f1d"},hovertemplate:"%{customdata} z 32 768<br>%{y:.2%}<extra>Dodatkowe przez podgląd</extra>"}
        ],
        layoutPatch:{
          meta:{n,batches,looks,alpha,end,peek,excess},
          shapes:[{type:"line",xref:"paper",yref:"y",x0:0,x1:1,y0:alpha,y1:alpha,line:{color:"#354458",dash:"dash",width:1.6}}],
          annotations:[{xref:"paper",yref:"y",x:1,y:alpha,xanchor:"right",yanchor:"bottom",showarrow:false,text:"Nominalne 5%",font:{size:11},bgcolor:"rgba(255,255,255,.85)"}]
        }
      };
    };
    return {layout:{
      title:{y:.91,yref:"container",yanchor:"top"},
      barmode:"stack",bargap:.55,
      xaxis:{range:[-.5,1.5],tickvals:x,ticktext:label},
      yaxis:{range:[0,.28],dtick:.05,tickformat:".0%",title:{text:"Odsetek fałszywych alarmów",standoff:6}},
      legend:{orientation:"h",x:0,y:-.18},margin:{l:65,r:18,t:121,b:95},
      uirevision:"rp4-31"
    },controls:[{label:"Liczba odczytów, w tym końcowy",value:8,options:schedules.map(v=>({label:String(v),value:v}))}],compute};
  },
  "rp4_26_kde_bandwidth.html":()=>{
    const n=64, mu=1.6, sigma=.52, invSqrt2Pi=1/Math.sqrt(2*Math.PI);
    const normal=(x,m,s)=>invSqrt2Pi*Math.exp(-.5*((x-m)/s)**2)/s;
    // One fixed simulated sample from the equal mixture N(-mu,sigma²), N(mu,sigma²).
    let seed=2026;
    const uniform=()=>{
      seed=(Math.imul(seed,1664525)+1013904223)>>>0;
      return (seed+.5)/4294967296;
    };
    const sample=Array.from({length:n},()=>{
      const center=uniform()<.5?-mu:mu;
      return center+sigma*Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform());
    }).sort((a,b)=>a-b);
    const x=Array.from({length:661},(_,i)=>(i-330)/50);
    const truth=x.map(t=>(normal(t,-mu,sigma)+normal(t,mu,sigma))/2);
    const ticks=sample.map(()=>-.035);
    const format=h=>h.toFixed(2).replace(".",",");
    const compute=([h])=>{
      const y=x.map(t=>sample.reduce((s,v)=>s+normal(t,v,h),0)/n);
      return {
        title:"Szerokość pasma w KDE<br><sup>h = "+format(h)+" · stała próba (n = "+n+")<br>Jądro Gaussa</sup>",
        data:[
          {type:"scatter",mode:"lines",x,y:truth,name:"Gęstość modelu",line:{color:"#5a6475",dash:"dash",width:2},hovertemplate:"x = %{x:.2f}<br>f(x) = %{y:.4f}<extra>Gęstość modelu</extra>"},
          {type:"scatter",mode:"lines",x,y,name:"Estymata KDE",line:{color:"#245ca6",width:2.8},hovertemplate:"x = %{x:.2f}<br>KDE = %{y:.4f}<extra>Estymata KDE</extra>"},
          {type:"scatter",mode:"markers",x:sample,y:ticks,name:"Obserwacje",marker:{symbol:"line-ns-open",color:"#a64917",size:9,line:{width:1.6}},hovertemplate:"Obserwacja: %{x:.3f}<extra></extra>"}
        ],
        layoutPatch:{meta:{h,n,mu,sigma}}
      };
    };
    return {layout:{
      title:{y:.92,yref:"container",yanchor:"top"},
      xaxis:{range:[-6.6,6.6],title:{text:"x",standoff:6}},
      yaxis:{range:[-.06,.75],tickvals:[0,.15,.3,.45,.6,.75],title:{text:"Gęstość",standoff:6}},
      legend:{orientation:"h",x:0,y:-.18},margin:{l:55,r:18,t:105,b:95},
      uirevision:"rp4-26"
    },controls:[{label:"Szerokość pasma h",min:.1,max:2.5,step:.05,value:.45,format}],compute};
  },
  "rp4_25_bootstrap_zero.html":()=>{
    const alpha=.05,cache=new Map();
    const compute=([n,s])=>{
      const key=n+":"+s;
      if(cache.has(key))return cache.get(key);
      const phat=s/n, logChoose=[0];
      for(let k=1;k<=n;k++)logChoose.push(logChoose[k-1]+Math.log((n-k+1)/k));
      const pmf=p=>{
        if(p===0||p===1)return logChoose.map((_,k)=>Number(k===n*p));
        const l=Math.log(p),r=Math.log1p(-p);
        const w=logChoose.map((c,k)=>Math.exp(c+k*l+(n-k)*r));
        const total=w.reduce((a,b)=>a+b,0);
        return w.map(v=>v/total);
      };
      const lowerCP=k=>{
        if(k===0)return 0;
        let l=0,r=1;
        for(let i=0;i<50;i++){
          const mid=(l+r)/2;
          const tail=pmf(mid).slice(k).reduce((a,b)=>a+b,0);
          if(tail<alpha/2)l=mid;else r=mid;
        }
        return (l+r)/2;
      };
      const probability=pmf(phat), quantile=q=>{
        let cumulative=0;
        for(let k=0;k<=n;k++){
          cumulative+=probability[k];
          if(cumulative>=q)return k/n;
        }
        return 1;
      };
      const percent=[quantile(alpha/2),quantile(1-alpha/2)];
      const basic=[2*phat-percent[1],2*phat-percent[0]];
      const exact=[lowerCP(s),1-lowerCP(n-s)];
      const left=Math.min(-.016,basic[0]-.02);
      const right=Math.min(1.02,Math.max(.115,exact[1]+.025,
        percent[1]+.04,phat+6*Math.sqrt(phat*(1-phat)/n)));
      const names=["Percentylowy","Podstawowy","Clopper–Pearson"], colors=["#245ca6","#a44e13","#156b47"];
      const intervals=[percent,basic,exact].map((ends,i)=>({type:"scatter",mode:"lines+markers",
        x:ends[0]===ends[1]?[ends[0]]:ends,y:ends[0]===ends[1]?[2-i]:[2-i,2-i],xaxis:"x2",yaxis:"y2",
        name:names[i],line:{color:colors[i],width:4},marker:{size:9,color:colors[i]},
        showlegend:false,hovertemplate:"Koniec przedziału: %{x:.2%}<extra>%{fullData.name}</extra>"}));
      const out={title:"Bootstrap odsetka wad<br><sup>"+(s===0?"Oba przedziały bootstrapowe: [0, 0]":"Zaobserwowany odsetek wad: "+(100*phat).toFixed(2)+"%")+"</sup>",
        data:[
          {type:"bar",x:logChoose.map((_,k)=>k/n),y:probability,width:.72/n,name:"Rozkład bootstrapowy",marker:{color:"#245ca6"},
            hovertemplate:"Odsetek w próbie bootstrapowej: %{x:.2%}<br>Masa: %{y:.2%}<extra></extra>"},
          ...intervals
        ],layoutPatch:{
          xaxis:{anchor:"y",range:[left,right],tickformat:".0%",showticklabels:false},
          xaxis2:{anchor:"y2",range:[left,right],tickformat:".0%",title:{text:"Odsetek wad",standoff:7},automargin:true},
          meta:{n,s,percent,basic,exact}
        }};
      cache.set(key,out);
      return out;
    };
    const first=compute([40,0]);
    return {data:first.data,layout:{
      title:{text:first.title,font:{size:18}},
      yaxis:{domain:[.52,1],title:{text:"Masa bootstrapowa",standoff:7},rangemode:"tozero",tickformat:".0%",automargin:true},
      yaxis2:{domain:[0,.31],range:[-.5,2.5],tickvals:[0,1,2],ticktext:["Clopper–Pearson","Podstawowy","Percentylowy"],automargin:true,zeroline:false},
      showlegend:false,margin:{l:110,r:18,t:65,b:70},
      annotations:[{xref:"paper",yref:"paper",x:0,y:.41,xanchor:"left",showarrow:false,
        text:"Przedziały nominalnie 95%",font:{size:11}}]
    },controls:[
      {label:"Liczebność próby n",options:[20,40,80,120].map(value=>({value,label:String(value)})),value:40},
      {label:"Zaobserwowane wady s",min:0,max:10,step:1,value:0}
    ],compute};
  },
  "rp4_24_metropolis_step.html":()=>{
    const N=2048,maxLag=60,scales=[.05,.1,.25,.5,1,1.5,2.4,4,8,12],cache=new Map();
    const steps=Array.from({length:N+1},(_,i)=>i),lags=Array.from({length:maxLag+1},(_,i)=>i);
    let seed=246813579;
    const uniform=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296;};
    const normal=()=>Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform());
    const initial=normal();
    const draws=Array.from({length:N},()=>[normal(),Math.log(uniform())]);

    const compute=([i])=>{
      if(!cache.has(i)){
        const scale=scales[i],path=[initial];
        let count=0,current=initial;
        for(const [z,logU] of draws){
          const proposal=current+scale*z;
          if(logU<=Math.min(0,(current*current-proposal*proposal)/2)){
            current=proposal;
            count++;
          }
          path.push(current);
        }
        // Empirical ACF of X, with a single sample mean and one denominator at all lags.
        const mean=path.reduce((sum,v)=>sum+v,0)/path.length;
        const centered=path.map(v=>v-mean);
        const denom=centered.reduce((sum,v)=>sum+v*v,0);
        const acf=lags.map(h=>{
          if(denom===0)return null;
          let numerator=0;
          for(let j=0;j+h<centered.length;j++)numerator+=centered[j]*centered[j+h];
          return numerator/denom;
        });
        const acceptance=count/N;
        cache.set(i,{
          title:"Krok Metropolisa dla N(0,1)<br><sup>Akceptacja: "+(100*acceptance).toFixed(1)+"%</sup>",
          data:[
            {type:"scatter",mode:"lines",x:steps,y:path,name:"Łańcuch Xₖ",line:{color:"#245ca6",width:2,shape:"hv"}},
            {type:"bar",x:lags,y:acf,xaxis:"x2",yaxis:"y2",name:"Autokorelacja z próby",marker:{color:"#156b47"}}
          ],layoutPatch:{meta:{scale,count,acceptance,N}}
        });
      }
      return cache.get(i);
    };
    const j0=6,first=compute([j0]);
    return {data:first.data,layout:{
      title:{text:first.title,font:{size:18}},
      xaxis:{range:[0,320],title:{text:"Krok łańcucha (początek)",standoff:7},anchor:"y",automargin:true},
      yaxis:{domain:[.59,1],title:{text:"Stan Xₖ",standoff:7},automargin:true},
      xaxis2:{range:[-.5,maxLag+.5],title:{text:"Opóźnienie (kroki)",standoff:7},anchor:"y2",automargin:true},
      yaxis2:{domain:[0,.35],range:[-.25,1.05],title:{text:"Autokorelacja",standoff:7},automargin:true},
      legend:{orientation:"h",y:-.22},margin:{l:65,r:18,t:65,b:105},
      annotations:[{xref:"paper",yref:"paper",x:0,y:.46,xanchor:"left",showarrow:false,
        text:"Autokorelacja z całej symulacji: 2048 kroków.",font:{size:11}}]
    },controls:[
      {label:"Skala propozycji s",min:0,max:scales.length-1,step:1,value:j0,format:i=>scales[i].toLocaleString("pl-PL")}
    ],compute};
  },
  "rp4_18_beta_binomial.html":()=>{
    const priors=[[1,1],[2,8],[20,80]],m=10,logFactorial=[0];
    for(let i=1;i<=320;i++)logFactorial.push(logFactorial[i-1]+Math.log(i));
    const logBeta=(a,b)=>logFactorial[a-1]+logFactorial[b-1]-logFactorial[a+b-1];
    const density=(a,b)=>{
      const normalization=logBeta(a,b);
      return p=>p===0?(a===1?b:0):p===1?(b===1?a:0):
        Math.exp((a-1)*Math.log(p)+(b-1)*Math.log1p(-p)-normalization);
    };
    const x=Array.from({length:1201},(_,i)=>i/1200),counts=Array.from({length:m+1},(_,i)=>i);
    const compute=([s,f,preset])=>{
      const [a,b]=priors[preset],aPost=a+s,bPost=b+f,mean=aPost/(aPost+bPost);
      const pmf=counts.map(j=>Math.exp(logFactorial[m]-logFactorial[j]-logFactorial[m-j]
        +logBeta(aPost+j,bPost+m-j)-logBeta(aPost,bPost)));
      return {title:"Aktualizacja beta–dwumianowa<br><sup>Prawdopodobieństwo wady następnej sztuki: "+(100*mean).toFixed(2)+"%</sup>",
        data:[
          {type:"scatter",mode:"lines",x,y:x.map(density(a,b)),name:"Prior: Beta("+a+", "+b+")",line:{color:"#687889",dash:"dash",width:2.5}},
          {type:"scatter",mode:"lines",x,y:x.map(density(aPost,bPost)),name:"Posterior: Beta("+aPost+", "+bPost+")",line:{color:"#245ca6",width:2.5}},
          {type:"bar",x:counts,y:pmf,xaxis:"x2",yaxis:"y2",name:"Prognoza dla 10 sztuk",marker:{color:"#156b47"},hovertemplate:"Wadliwe sztuki: %{x}<br>Prawdopodobieństwo: %{y:.2%}<extra></extra>"}
        ],layoutPatch:{meta:{a,b,aPost,bPost,mean}}};
    };
    const initial=compute([7,93,0]);
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      xaxis:{range:[0,1],title:{text:"Odsetek wad p",standoff:7},anchor:"y",automargin:true},
      yaxis:{domain:[.59,1],title:{text:"Gęstość",standoff:7},rangemode:"tozero",automargin:true},
      xaxis2:{range:[-.6,m+.6],dtick:1,title:{text:"Liczba wad w następnych 10 sztukach",standoff:7},anchor:"y2",automargin:true},
      yaxis2:{domain:[0,.36],tickformat:".0%",title:{text:"Prawdopodobieństwo",standoff:7},rangemode:"tozero",automargin:true},
      legend:{orientation:"h",y:-.22},margin:{l:65,r:18,t:65,b:105}
    },controls:[
      {label:"Sztuki wadliwe s",min:0,max:100,step:1,value:7},
      {label:"Sztuki bez wady f",min:0,max:100,step:1,value:93},
      {label:"Prior",options:priors.map(([a,b],value)=>({value,label:"Beta("+a+", "+b+")"})),value:0}
    ],compute};
  },
  "rp4_15_polynomial_validation.html":()=>{
    // Only the 110 development observations from the RP4-15 laboratory:
    // [predictor, response, index of the held-out validation fold (0 to 4)].
    const rows=[
      [-0.02755870806047689,-0.39628553318680226,1],[0.9202583112763341,1.8279638608040718,4],
      [-0.10798055654804495,2.167151154115008,1],[-1.2443745409821663,-0.5219890094013682,2],
      [-1.4609541935154802,-1.7230137450831409,4],[1.0109283883163465,1.366649878088843,2],
      [-0.5292823010519689,1.0221072133589382,1],[-0.7226327843925504,1.0913119881883573,3],
      [-0.5803306627613951,1.075708982202214,2],[-0.8091621743165542,0.11435671096776923,0],
      [-1.6262162660215278,-1.9095229613001996,3],[0.07753688457734231,1.6367065595622343,1],
      [1.176124243102017,1.4906444617075054,4],[1.30358103350228,1.6017476212928783,4],
      [-0.8000339850194007,0.07406824982415067,3],[-0.3349174280301348,1.2366787426077723,0],
      [0.32011381208222467,1.9630113084003944,0],[-0.5179978915678078,1.6724451804142628,3],
      [1.7872791639185936,0.7154516078331247,1],[1.0968486305234997,1.5676971090698633,2],
      [-1.24697135559054,0.45358782302164846,1],[1.256972247486602,0.8383932903695996,0],
      [-1.0884320843705693,-0.3020920635400053,0],[-0.05054773570995419,1.3639899276227314,3],
      [0.6111392107405278,1.6079356953277757,4],[0.10326737338099345,1.1041536489511934,4],
      [-0.8800330232164293,1.3490160322591893,2],[0.4272575241368135,1.8940256320279518,3],
      [-1.1339059935488058,-0.08165882210421724,0],[-1.5454480256472976,-1.7338631080677307,1],
      [-1.2184096005137839,0.18378126584435228,0],[1.1898492620857306,0.5712808562624577,1],
      [-0.27635175726227423,2.5572294920679184,4],[0.9801395465906073,1.3633703480945902,4],
      [1.5579934292181137,0.9248589026896197,4],[-1.486622394231786,-0.8196760090339157,2],
      [0.6006642332827625,1.2137636368647484,0],[1.8339204547824735,0.8473349777193336,4],
      [-0.5878062648674383,0.8740315762893249,2],[0.3972639690783235,2.033911212624154,1],
      [1.6690531985713628,2.154163174526219,3],[0.4176024232104232,1.006108036366518,0],
      [1.6794006421491128,1.2938573857919495,1],[-1.2905872327078054,-1.2463545758625172,3],
      [-0.31922696031746467,0.431488847732727,3],[-1.9054702853128958,-2.874234228723941,4],
      [0.41726298709455145,1.1461793886433456,0],[1.524744717398094,1.1312277984085912,0],
      [-0.9312042726549143,0.39669740008727183,4],[-1.1623355150551218,0.27573157947201,0],
      [-1.0946677726263863,0.2553530360809087,2],[0.2681990334577957,1.126718945919882,1],
      [0.7956606866099545,1.6244761758167015,1],[-1.8691264872123385,-2.033744667690118,2],
      [0.7025568913984923,1.7545637395464435,2],[0.6527224818903816,1.263786351970314,4],
      [1.788248333246651,-0.07662209923462404,2],[-0.6248578159924225,0.7446670802431183,3],
      [0.8695780213055744,2.2368653824411684,1],[-0.6195976853308314,0.522226554098398,2],
      [-0.9537878147528001,0.6551404686515396,1],[-0.8735460275976168,-0.0036373013834841705,0],
      [1.1509065052911343,1.8300072737810187,2],[1.6205753467086956,1.053793575782647,4],
      [1.8678488006495622,0.12596121550397915,3],[0.7839794805351334,1.3331925610550603,0],
      [-0.7252841342450194,-0.4921768006028828,1],[-0.5392767954704345,0.4251434307482575,3],
      [0.2535094980101822,2.619199129332548,1],[-1.6643624441492366,-2.494660415843339,0],
      [0.5561050088918655,2.1089335957225166,3],[-1.628445804970211,-2.023498029993396,4],
      [-0.3337161507398805,1.1861433661608773,0],[0.6743711536403603,1.1395867960426096,3],
      [1.4283147599465873,1.682557127246279,4],[-1.5960768315760716,-2.0218728091537193,1],
      [-0.5670751256344744,0.5836820708417493,4],[-0.00017991035522424426,1.9645608209872691,3],
      [-0.2091923938451168,1.6735768769648107,2],[-0.20647781839958723,1.6762773197096497,3],
      [0.5434832165786054,1.014784071261231,4],[-1.2842607452982553,-0.5733899437519384,4],
      [1.2786183257488415,1.7233393303407016,4],[0.4055284853616046,1.6022781026679034,0],
      [-1.5286014219024189,-1.2774187046899306,3],[1.56183643319872,1.8090118335338636,0],
      [0.8033635580034217,2.068626869812523,1],[-0.714649218185917,0.4361655543069558,2],
      [-0.8884031379993638,1.6958386985522917,1],[-0.020681288331775072,0.7534942914470603,0],
      [-1.3589027493277208,-1.4313175894947123,2],[0.18424091960257005,2.686967015900829,4],
      [1.6017983960168882,1.3017626037414622,4],[-1.7291425575178376,-2.03827994577807,2],
      [1.8338576038561354,0.2823616581708864,0],[-1.7650591299376681,-2.040149913312721,2],
      [1.3689117188941031,2.0220294697762853,2],[-0.38866609788170425,1.0455078423856863,0],
      [1.5535817052667067,0.74369015687262,3],[-0.36255586470933876,2.2982098549352177,3],
      [-1.9485684490202786,-3.0776395856283822,2],[-0.7447186909505197,0.8925451918044252,1],
      [0.19393225849852103,2.0178683149951264,2],[-1.073207114430771,-1.0476212306129677,1],
      [1.9589446703380138,0.6991224632713524,3],[0.5133914494523624,1.6723739070893362,3],
      [1.673587431482387,1.6171945209331975,0],[-0.13092639542605955,2.1595762115715744,3],
      [1.7684834778821368,0.11697902316376829,1],[1.6188162902134113,1.3538548156087447,2]
    ];
    const span=Array.from({length:201},(_,i)=>-2+i/50), degrees=Array.from({length:8},(_,i)=>i+1);
    const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
    const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
    const features=(x,d)=>Array.from({length:d},(_,j)=>x**(j+1));
    function ridge(train,d){
      const X=train.map(([x])=>features(x,d));
      const y=train.map(([,v])=>v), m=mean(y);
      const mu=Array.from({length:d},(_,j)=>mean(X.map(r=>r[j])));
      const sd=mu.map((v,j)=>Math.sqrt(mean(X.map(r=>(r[j]-v)**2))));
      const columns=mu.map((v,j)=>X.map(r=>(r[j]-v)/sd[j]));
      // Cholesky solve for the standardized ridge system, alpha=1.
      const L=Array.from({length:d},()=>Array(d).fill(0));
      for(let i=0;i<d;i++)for(let j=0;j<=i;j++){
        let a=dot(columns[i],columns[j])+Number(i===j);
        for(let k=0;k<j;k++)a-=L[i][k]*L[j][k];
        L[i][j]=i===j?Math.sqrt(a):a/L[j][j];
      }
      const yc=y.map(v=>v-m), z=Array(d), b=Array(d);
      for(let i=0;i<d;i++){
        let a=dot(columns[i],yc);
        for(let j=0;j<i;j++)a-=L[i][j]*z[j];
        z[i]=a/L[i][i];
      }
      for(let i=d-1;i>=0;i--){
        let a=z[i];
        for(let j=i+1;j<d;j++)a-=L[j][i]*b[j];
        b[i]=a/L[i][i];
      }
      return x=>m+dot(features(x,d).map((v,j)=>(v-mu[j])/sd[j]),b);
    }
    const parts=Array.from({length:5},(_,k)=>[rows.filter(r=>r[2]!==k),rows.filter(r=>r[2]===k)]);
    const mse=(r,f)=>mean(r.map(([x,y])=>(y-f(x))**2));
    const curves=degrees.map(d=>{
      const models=parts.map(([tr])=>ridge(tr,d));
      return {
        train:mean(parts.map(([tr],k)=>mse(tr,models[k]))),
        validation:mean(parts.map(([,va],k)=>mse(va,models[k]))),
        curve:span.map(models[0])
      };
    });
    const validation=curves.map(r=>r.validation), training=curves.map(r=>r.train);
    const best=degrees[validation.indexOf(Math.min(...validation))];
    const blue="#245ca6", orange="#a34a15", violet="#69468d";
    const pl=(x,n)=>x.toFixed(n).replace(".",",");
    const upperPoint=(group,name,color,symbol)=>({type:"scatter",mode:"markers",x:group.map(r=>r[0]),y:group.map(r=>r[1]),name,marker:{color,symbol,size:6,opacity:.75},hovertemplate:"x = %{x:.3f}<br>y = %{y:.3f}<extra>"+name+"</extra>"});
    const error=(y,color,name,dash)=>({type:"scatter",mode:"lines+markers",x:degrees,y,name,xaxis:"x2",yaxis:"y2",showlegend:false,line:{color,dash,width:2},marker:{size:6},hovertemplate:"Stopień %{x}<br>MSE %{y:.6f}<extra>"+name+"</extra>"});
    const compute=([d])=>{
      const v=curves[d-1], excess=v.validation-validation[best-1];
      return {
        title:"Dobór stopnia wielomianu<br><sup>Stopień "+d+" · MSE treningu: "+pl(v.train,4)+
          "<br>MSE walidacji CV: "+pl(v.validation,4)+
          "<br>Minimum CV: stopień "+best+" · różnica: "+pl(excess,5)+"</sup>",
        data:[
          {type:"scatter",mode:"lines",x:span,y:v.curve,name:"Dopasowanie",line:{color:violet,width:2.4},hovertemplate:"x = %{x:.3f}<br>ŷ = %{y:.3f}<extra>Dopasowanie w foldzie 1</extra>"},
          upperPoint(parts[0][0],"Trening",blue,"circle"),
          upperPoint(parts[0][1],"Walidacja",orange,"diamond-open"),
          error(training,blue,"Trening: średnia z 5 foldów","dot"),
          error(validation,orange,"Walidacja: średnia z 5 foldów","solid")
        ],
        layoutPatch:{
          meta:{d,best,train:v.train,validation:v.validation,counts:parts.map(([t,h])=>[t.length,h.length])},
          shapes:[{type:"line",xref:"x2",yref:"y2 domain",x0:d,x1:d,y0:0,y1:1,layer:"below",line:{color:violet,dash:"dash",width:1.5}}]
        }
      };
    };
    return {layout:{
      title:{y:.96,yref:"container",yanchor:"top",pad:{t:3}},
      xaxis:{anchor:"y",range:[-2.08,2.08],title:{text:"Predyktor x",standoff:3}},
      yaxis:{domain:[.51,1],range:[-4.8,3.8],title:{text:"Fold 1: y",standoff:4}},
      xaxis2:{anchor:"y2",range:[.6,8.4],dtick:1,title:{text:"Stopień wielomianu",standoff:6}},
      yaxis2:{domain:[0,.34],range:[-.57,.055],type:"log",tickvals:[.3,.5,1],ticktext:["0,3","0,5","1"],title:{text:"MSE (skala log.)",standoff:4}},
      legend:{orientation:"h",x:0,y:-.22},margin:{l:60,r:18,t:108,b:88},uirevision:"rp4-15"
    },controls:[{label:"Stopień wielomianu",value:2,options:degrees.map(d=>({label:String(d),value:d}))}],compute};
  },
  "rp4_13_regression_influence.html":()=>{
    // The eight observations are from the RP4-13 laboratory.
    const tx=[1,2,3,4,5,6,7,8], y=[4.8,5.1,6.0,6.1,7.2,7.4,8.1,8.9];
    const fit=(xs,ys)=>{
      const n=xs.length, mx=xs.reduce((s,x)=>s+x,0)/n, my=ys.reduce((s,v)=>s+v,0)/n;
      const sxx=xs.reduce((s,x)=>s+(x-mx)**2,0);
      const slope=xs.reduce((s,x,i)=>s+(x-mx)*(ys[i]-my),0)/sxx;
      return {mx,sxx,slope,predict:x=>my+slope*(x-mx)};
    };
    const baseline=fit(tx,y), span=[0,16], range=[-.5,16.5], yrange=[-1,19], end=span.map(baseline.predict);
    const fixed=(x,d=3)=>(Math.abs(x)<.5*10**(-d)?0:x).toFixed(d).replace(".",",");
    const compute=([t0,e0])=>{
      const yPred=baseline.predict(t0), y0=yPred+e0;
      const revised=fit([...tx,t0],[...y,y0]);
      const h=1/(tx.length+1)+(t0-revised.mx)**2/revised.sxx;
      const pred=revised.predict(t0), e1=y0-pred, delta=revised.slope-baseline.slope;
      const moveAtMean=revised.predict(baseline.mx)-baseline.predict(baseline.mx);
      return {
        title:"Wpływ jednej obserwacji<br><sup>Dźwignia po dodaniu h = "+fixed(h)+
          "<br>Reszta przed: "+fixed(e0)+" · po: "+fixed(e1)+
          "<br>Zmiana nachylenia Δβ₁ = "+fixed(delta)+"</sup>",
        data:[
          {type:"scatter",mode:"lines",x:span,y:end,name:"Przed dodaniem",line:{color:"#245ca6",width:3,dash:"dash"},hoverinfo:"skip"},
          {type:"scatter",mode:"lines",x:span,y:span.map(revised.predict),name:"Po dodaniu",line:{color:"#aa471c",width:2.4},hoverinfo:"skip"},
          {type:"scatter",mode:"markers",x:tx,y,name:"Dane z rozdziału",marker:{color:"#245ca6",size:7},hovertemplate:"t = %{x}<br>y = %{y:.2f}<extra>Dane z rozdziału</extra>"},
          {type:"scatter",mode:"lines",x:[t0,t0],y:[yPred,y0],name:"Reszta przed dodaniem",showlegend:false,line:{color:"#725598",dash:"dot",width:2},hoverinfo:"skip"},
          {type:"scatter",mode:"markers",x:[t0],y:[y0],name:"Nowy punkt",
            marker:{color:"#725598",symbol:"diamond-open",size:12,line:{width:2}},
            customdata:[[h,e0,e1,delta,moveAtMean]],
            hovertemplate:"t = %{x:.2f}<br>y = %{y:.3f}<br>Dźwignia h = %{customdata[0]:.3f}<br>Reszta przed: %{customdata[1]:.3f}<br>Reszta po: %{customdata[2]:.3f}<br>Δβ₁ = %{customdata[3]:.3f}<br>Zmiana prognozy w t = 4,5: %{customdata[4]:.3f}<extra>Nowy punkt</extra>"}
        ],
        layoutPatch:{meta:{t0,y0,e0,e1,h,delta,moveAtMean,slopeBefore:baseline.slope,slopeAfter:revised.slope}}
      };
    };
    const controls=[
      {label:"Czas t nowego punktu",min:0,max:16,step:.5,value:4.5},
      {label:"Odchylenie od starej prostej",min:-4,max:4,step:.25,value:4,format:v=>fixed(v,2)}
    ];
    const initial=compute(controls.map(c=>c.value));
    return {data:initial.data,layout:{
      title:{text:initial.title,y:.96,yref:"container",yanchor:"top",pad:{t:5}},
      xaxis:{title:{text:"Czas t",standoff:6},range},yaxis:{title:{text:"Wynik y",standoff:6},range:yrange},
      legend:{orientation:"h",x:0,y:-.18},margin:{l:50,r:18,t:108,b:100},uirevision:"rp4-13"
    },controls,compute};
  },
  "rp4_12_multiple_testing.html":()=>{
    const examples=[[3,18,41,200],[4,29,35,200]],rank=[1,2,3,4],m=rank.length;
    const methods=["Bonferroni","Holm","BH"];
    const compute=([level,scenario])=>{
      // Data and choices of the common numeric level are in thousandths;
      // compare integer cross-products so equality at a threshold is included.
      const k=Math.round(level*1000),raw=examples[scenario],p=raw.map(x=>x/1000);
      const bonf=raw.map(v=>m*v<=k),holm=[],bh=[];
      let reached=true,R=0;
      for(let j=0;j<m;j++){
        reached=reached&&(m-j)*raw[j]<=k;
        holm.push(reached);
        if(m*raw[j]<=k*(j+1))R=j+1;
      }
      for(let j=0;j<m;j++)bh.push(j<R);
      const decisions=[bonf,holm,bh], counts=decisions.map(d=>d.filter(Boolean).length);
      const cut=(y,name,color,dash)=>({type:"scatter",mode:"lines+markers",x:rank,y,name,line:{color,dash,width:2},marker:{size:5}});
      const yesX=[],yesY=[],noX=[],noY=[];
      for(let i=0;i<methods.length;i++)for(let j=0;j<m;j++){
        const ok=decisions[i][j];
        (ok?yesX:noX).push(rank[j]);
        (ok?yesY:noY).push(2-i);
      }
      const decisionTrace=(x,y,name,color,symbol)=>({type:"scatter",mode:"markers",x,y,xaxis:"x2",yaxis:"y2",
        name,marker:{color,symbol,size:11},hovertemplate:"Pozycja %{x}<extra>%{fullData.name}</extra>",showlegend:false});
      return {title:"Wielokrotne testowanie<br><sup>Odrzucone: Bonferroni "+counts[0]+" · Holm "+counts[1]+" · BH "+counts[2]+"</sup>",
        data:[
          {type:"scatter",mode:"markers",x:rank,y:p,name:"Uporządkowane wartości p",marker:{color:"#172f47",size:9}},
          cut(rank.map(()=>level/m),"Bonferroni","#245ca6","dot"),
          cut(rank.map(j=>level/(m-j+1)),"Holm","#a44e13","dash"),
          cut(rank.map(j=>j*level/m),"Benjamini–Hochberg","#156b47","solid"),
          decisionTrace(yesX,yesY,"Odrzucona","#156b47","circle"),
          decisionTrace(noX,noY,"Nieodrzucona","#677483","x")
        ],layoutPatch:{meta:{decisions,counts}}};
    };
    const initial=compute([.05,0]);
    const rankAxis={range:[.6,4.4],tickmode:"array",tickvals:rank};
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      xaxis:{...rankAxis,anchor:"y",showticklabels:false},
      yaxis:{domain:[.44,1],type:"log",range:[-3.1,-.56],title:{text:"Wartość p (skala log)",standoff:7},tickvals:[.001,.003,.01,.03,.1,.2],automargin:true},
      xaxis2:{...rankAxis,anchor:"y2",title:{text:"Pozycja po posortowaniu p",standoff:7},automargin:true},
      yaxis2:{domain:[0,.30],range:[-.55,2.55],tickvals:[0,1,2],ticktext:["BH","Holm","Bonf."],automargin:true,zeroline:false},
      legend:{orientation:"h",y:-.22},margin:{l:65,r:18,t:65,b:105},
      annotations:[{xref:"paper",yref:"paper",x:0,y:.37,xanchor:"left",showarrow:false,
        text:"● odrzucona; × nieodrzucona",font:{size:11}}]
    },controls:[
      {label:"Poziom liczbowy α = q",min:.005,max:.2,step:.005,value:.05,format:x=>(100*x).toFixed(1)+"%"},
      {label:"Przykład",options:[{value:0,label:"Cztery testy z rozdziału"},{value:1,label:"BH mimo niespełnionego progu"}],value:0}
    ],compute};
  },
  "rp4_11_binomial_coverage.html":()=>{
    const alpha=.05,z=1.959963984540054,colors=["#a44e13","#245ca6","#156b47"];
    const names=["Wald","Wilson","Clopper–Pearson"],cache=new Map();
    const clip=x=>Math.max(0,Math.min(1,x));

    // Start near the mode so the tails are computed without underflow
    // of the initial mass at k=0 when p is near 1.
    const binomial=(n,p)=>{
      const weights=new Float64Array(n+1);
      if(p===0){weights[0]=1;return weights;}
      if(p===1){weights[n]=1;return weights;}
      const mode=Math.min(n,Math.floor((n+1)*p)), odds=p/(1-p);
      weights[mode]=1;
      for(let k=mode;k>0;k--)weights[k-1]=weights[k]*k/((n-k+1)*odds);
      for(let k=mode;k<n;k++)weights[k+1]=weights[k]*(n-k)*odds/(k+1);
      const total=weights.reduce((sum,v)=>sum+v,0);
      return weights.map(v=>v/total);
    };
    const lowerExact=(n,k)=>{
      if(k===0)return 0;
      let l=0,r=1;
      for(let i=0;i<50;i++){
        const mid=(l+r)/2,weights=binomial(n,mid);
        let tail=0;
        for(let j=k;j<=n;j++)tail+=weights[j];
        if(tail<alpha/2)l=mid;else r=mid;
      }
      return (l+r)/2;
    };
    const covers=([l,r],p)=>l<=p+1e-14&&p<=r+1e-14;
    const intervals=n=>{
      const wald=[],wilson=[],exact=[];
      const lowers=Array.from({length:n+1},(_,k)=>lowerExact(n,k));
      for(let k=0;k<=n;k++){
        const p=k/n, v=p*(1-p)/n, hw=z*Math.sqrt(v), d=1+z*z/n;
        const c=(p+z*z/(2*n))/d, hs=z*Math.sqrt(v+z*z/(4*n*n))/d;
        wald.push([clip(p-hw),clip(p+hw)]);
        wilson.push([k===0?0:clip(c-hs),k===n?1:clip(c+hs)]);
        exact.push([lowers[k],1-lowers[n-k]]);
      }
      return [wald,wilson,exact];
    };
    const mass=(w,accepted)=>clip(accepted.reduce((s,k)=>s+w[k],0));
    const curve=(n,is)=>{
      const bounds=[...new Set([0,1,...is.flat()])].sort((a,b)=>a-b);
      const x=[],y=[];
      // No line across a jump. Segment endpoints are one-sided limits.
      for(let j=1;j<bounds.length;j++){
        const l=bounds[j-1],r=bounds[j];
        if(r-l<=1e-14)continue;
        const mid=(l+r)/2,accept=is.flatMap((b,k)=>b[0]<mid&&mid<b[1]?[k]:[]);
        const m=Math.max(2,Math.ceil(450*(r-l)));
        for(let i=0;i<=m;i++){
          const p=i===0?l:i===m?r:l+(r-l)*i/m;
          x.push(p);y.push(mass(binomial(n,p),accept));
        }
        x.push(null);y.push(null);
      }
      return {x,y};
    };
    const compute=([n,p])=>{
      if(!cache.has(n)){
        const is=intervals(n);
        cache.set(n,{is,curves:is.map(a=>curve(n,a))});
      }
      const {is,curves}=cache.get(n),weights=binomial(n,p);
      const values=is.map(row=>mass(weights,row.flatMap((b,k)=>covers(b,p)?[k]:[])));
      return {title:"Pokrycie przedziałów dla proporcji<br><sup>Wald "+(100*values[0]).toFixed(1)+"% · Wilson "+(100*values[1]).toFixed(1)+"% · C–P "+(100*values[2]).toFixed(1)+"%</sup>",
        data:[
          ...curves.map((c,i)=>({type:"scatter",mode:"lines",...c,name:names[i],legendgroup:names[i],hoverinfo:"skip",line:{color:colors[i],width:2},connectgaps:false})),
          {type:"scatter",mode:"lines",x:[0,1],y:[.95,.95],name:"Nominalne 95%",hoverinfo:"skip",line:{color:"#687889",dash:"dash"}},
          ...values.map((y,i)=>({type:"scatter",mode:"markers",x:[p],y:[y],name:names[i],legendgroup:names[i],showlegend:false,cliponaxis:false,marker:{color:colors[i],size:8,symbol:["square","circle","diamond-open"][i]},hovertemplate:"p = %{x:.3f}<br>Pokrycie: %{y:.2%}<extra>%{fullData.name}</extra>"}))
        ],layoutPatch:{shapes:[{type:"line",xref:"x",yref:"paper",x0:p,x1:p,y0:0,y1:1,layer:"below",line:{color:"#687889",dash:"dot",width:1}}]}};
    };
    const initial=compute([10,.05]);
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      xaxis:{range:[0,1],title:{text:"Prawdziwa proporcja p",standoff:7},automargin:true},
      yaxis:{range:[0,1.02],tickformat:".0%",title:{text:"Prawdopodobieństwo pokrycia",standoff:7},automargin:true},
      legend:{orientation:"h",y:-.22},margin:{l:65,r:18,t:65,b:105},
      annotations:[{xref:"paper",yref:"paper",x:0,y:1.04,xanchor:"left",showarrow:false,
        text:"Znaczniki: pokrycie dla wybranego p.",font:{size:11}}]
    },controls:[
      {label:"Liczebność próby n",options:[5,10,20,30,50,100].map(value=>({value,label:String(value)})),value:10},
      {label:"Prawdziwa proporcja p",min:0,max:1,step:.005,value:.05}
    ],compute};
  },
  "rp3_euler_maruyama.html":()=>{
    const N=4096,w=[0];let seed=12345;
    const uniform=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;};
    for(let i=1;i<=N;i++)w.push(w[i-1]+Math.sqrt(-2*Math.log(uniform())/N)*Math.cos(2*Math.PI*uniform()));
    const x=Array.from({length:N+1},(_,i)=>i/N);
    const compute=([mu,sigma,level])=>{
      const m=2**level,k=N/m,h=1/m,t=[0],euler=[1],milstein=[1],errEuler=[0],errMilstein=[0];
      const exact=x.map((v,i)=>Math.exp((mu-sigma*sigma/2)*v+sigma*w[i]));
      for(let i=1;i<=m;i++){
        const dW=w[i*k]-w[(i-1)*k], factor=1+mu*h+sigma*dW;
        t.push(i*h);
        euler.push(euler[i-1]*factor);
        // For g(X)=sigma*X, the scalar Milstein coefficient g*g' is sigma^2*X.
        milstein.push(milstein[i-1]*(factor+sigma*sigma*(dW*dW-h)/2));
        errEuler.push(Math.abs(euler[i]-exact[i*k]));
        errMilstein.push(Math.abs(milstein[i]-exact[i*k]));
      }
      const axes={xaxis:"x2",yaxis:"y2"}, methodMode=m<=128?"lines+markers":"lines";
      const blue={color:"#245ca6",width:2}, orange={color:"#a44e13",width:2,dash:"dash"};
      return {data:[
        {type:"scatter",mode:"lines",x,y:exact,name:"Rozwiązanie dokładne",line:{color:"#687889",width:3}},
        {type:"scatter",mode:methodMode,x:t,y:euler,name:"Euler–Maruyama",legendgroup:"euler",line:blue,marker:{size:4}},
        {type:"scatter",mode:"lines",x:t,y:errEuler,...axes,name:"Błąd Eulera–Maruyamy",legendgroup:"euler",showlegend:false,line:blue},
        {type:"scatter",mode:methodMode,x:t,y:milstein,name:"Milstein",legendgroup:"milstein",line:orange,marker:{size:4,symbol:"diamond-open"}},
        {type:"scatter",mode:"lines",x:t,y:errMilstein,...axes,name:"Błąd Milsteina",legendgroup:"milstein",showlegend:false,line:orange}
      ],title:"Euler–Maruyama i Milstein<br><sup>Błędy w t = 1: EM "+errEuler[m].toPrecision(3)+", Milstein "+errMilstein[m].toPrecision(3)+"</sup>"};
    };
    const initial=compute([.5,.8,5]);
    return {data:initial.data,layout:{
      title:{text:initial.title,font:{size:18}},
      xaxis:{anchor:"y",range:[0,1],showticklabels:false},
      yaxis:{domain:[.57,1],title:{text:"Xₜ",standoff:7},automargin:true},
      xaxis2:{anchor:"y2",range:[0,1],title:{text:"Czas t",standoff:7},automargin:true},
      yaxis2:{domain:[0,.44],title:{text:"Błąd bezwzględny",standoff:7},rangemode:"tozero",automargin:true},
      legend:{orientation:"h",y:-.23},margin:{l:65,r:18,t:65,b:105},
      annotations:[{xref:"paper",yref:"paper",x:0,y:.50,xanchor:"left",showarrow:false,
        text:"Ten sam szum; błędy w węzłach siatki.",font:{size:11}}]
    },controls:[
      {label:"Dryf μ",min:-1,max:1,step:.1,value:.5},
      {label:"Dyfuzja σ",min:0,max:1.5,step:.1,value:.8},
      {label:"Podział dyadyczny",options:Array.from({length:11},(_,i)=>({value:i+2,label:String(2**(i+2))+" przedziałów"})),value:5}
    ],compute};
  }
};
