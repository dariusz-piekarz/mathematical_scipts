/* Safe, deliberately limited TeX prose reader. Math is passed unchanged to KaTeX. */
// Tokenize Python listings as text; never interpret source as HTML.
function colorPythonListing(pre,source){
  const tokens=/#.*|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\b(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?\b|\b(?:import|from|as|def|class|return|for|in|while|if|elif|else|try|except|finally|with|yield|raise|break|continue|pass|lambda|and|or|not|is|None|True|False|assert|del|global|nonlocal)\b/g;
  let last=0;
  for(const m of source.matchAll(tokens)){
    pre.append(document.createTextNode(source.slice(last,m.index)));
    const span=document.createElement("span"), token=m[0];
    span.textContent=token;
    span.style.color=token[0]==="#"?"#64748b":/^['"]/.test(token)?"#15803d":/^\d/.test(token)?"#b45309":"#7c3aed";
    pre.append(span);last=m.index+token.length;
  }
  pre.append(document.createTextNode(source.slice(last)));
}
function buildProsePreview(container, source, moduleId) {
  const fragment=document.createDocumentFragment();
  const complexExpAnchors=new WeakSet();
  // Sticky matching avoids allocating the unconsumed suffix at every token.
  const at=(pattern,text,offset)=>{pattern.lastIndex=offset;return pattern.exec(text);};
  // Match the indexer's semantic environment families (including starred aliases).
  const environmentGroups = {
    result:{twierdzenie:'Twierdzenie',theorem:'Twierdzenie',lemat:'Lemat',lemma:'Lemat',
      stwierdzenie:'Stwierdzenie',proposition:'Stwierdzenie',wniosek:'Wniosek',corollary:'Wniosek',
      fakt:'Fakt',fact:'Fakt',claim:'Teza',teza:'Teza','tezа':'Teza'},
    definition:{definicja:'Definicja',definition:'Definicja',oznaczenie:'Oznaczenie',notation:'Oznaczenie'},
    example:{przyklad:'Przykład',example:'Przykład',kontrprzyklad:'Kontrprzykład',counterexample:'Kontrprzykład'},
    remark:{uwaga:'Uwaga',remark:'Uwaga',remarks:'Uwagi',obserwacja:'Obserwacja',observation:'Obserwacja'},
    exercise:{zadanie:'Zadanie',exercise:'Zadanie',problem:'Zadanie',cwiczenie:'Ćwiczenie','ćwiczenie':'Ćwiczenie'},
    proof:{proof:'Dowód',dowod:'Dowód','dowód':'Dowód'}
  };
  const environments=new Map(Object.entries(environmentGroups).flatMap(([kind,names])=>
    Object.entries(names).map(([name,label])=>[name,{kind,label}])));
  function tablePreview(source, root) {
    const wrapper=document.createElement('div'), table=document.createElement('table');
    wrapper.className='preview-table-scroll';table.className='preview-table';wrapper.append(table);root.append(wrapper);
    let cells=[], cell='', depth=0, environmentDepth=0, lastRow=null;
    const finishRow=()=>{
      cells.push(cell);cell='';
      if(cells.some(value=>value.trim())){
        lastRow=table.insertRow();
        for(const value of cells)parse(value,lastRow.insertCell(),true);
      }
      cells=[];
    };
    for(let i=0;i<source.length;){
      if(source[i]==='%'){while(i<source.length&&source[i]!=='\n')i++;continue;}
      const math=at(/(\$\$|\$|\\\[|\\\()/y,source,i);
      if(math){
        const left=math[0], right=left==='\\['?'\\]':left==='\\('?'\\)':left;
        const start=i;i+=left.length;
        while(i<source.length&&!source.startsWith(right,i))i+=source[i]==='\\'?2:1;
        if(i<source.length)i+=right.length;
        cell+=source.slice(start,i);continue;
      }
      const env=at(/\\(begin|end)\{[^}]+\}/y,source,i);
      if(env){environmentDepth+=env[1]==='begin'?1:-1;cell+=env[0];i+=env[0].length;continue;}
      if(depth===0&&environmentDepth===0){
        const rule=at(/\\(?:hline|toprule|midrule|bottomrule)\b/y,source,i);
        if(rule){
          if(cell.trim()||cells.length)finishRow();
          (lastRow||table).classList.add(lastRow?'preview-rule-bottom':'preview-rule-top');
          i+=rule[0].length;continue;
        }
        if(source.startsWith('\\\\',i)){
          finishRow();i+=2;
          const spacing=at(/\s*\[[^\]]*\]/y,source,i);if(spacing)i+=spacing[0].length;
          continue;
        }
        if(source[i]==='&'){cells.push(cell);cell='';i++;continue;}
      }
      if(source[i]==='\\'&&i+1<source.length){cell+=source.slice(i,i+2);i+=2;continue;}
      if(source[i]==='{')depth++;else if(source[i]==='}')depth--;
      cell+=source[i++];
    }
    finishRow();
  }
  function parse(text, root, inline=false) {
    let i=0, paragraph=null;
    let line=1, lineBreak=text.indexOf('\n');
    const mark=(element,offset)=>{
      if(inline)return;
      while(lineBreak>=0 && lineBreak<offset){line++;lineBreak=text.indexOf('\n',lineBreak+1);}
      element.dataset.sourceLine=line;
    };
    const parents=[root];
    const parent=()=>parents[parents.length-1];
    const flush=()=>{paragraph=null;};
    const target=()=>inline?root:(paragraph||(paragraph=document.createElement('p'),mark(paragraph,i),parent().append(paragraph),paragraph));
    const append=value=>target().append(typeof value==='string'?document.createTextNode(value):value);
    function whitespace(){
      while(i<text.length){
        if(/\s/.test(text[i])){i++;continue;}
        if(text[i]==='%'){while(i<text.length&&text[i]!=='\n')i++;continue;}
        break;
      }
    }
    function group(open='{',close='}') {
      whitespace(); if(text[i]!==open)return null;
      const start=++i;let depth=1;
      while(i<text.length){
        if(text[i]==='\\'){i+=2;continue;}
        // Braces in TeX comments do not belong to the argument.
        if(text[i]==='%'){while(i<text.length&&text[i]!=='\n')i++;continue;}
        if(text[i]===open)depth++;
        if(text[i]===close && --depth===0){const value=text.slice(start,i);i++;return value;}
        i++;
      }
      return text.slice(start);
    }
    while(i<text.length) {
      if(text[i]==='%'){while(i<text.length && text[i]!=='\n')i++;continue;}
      if(text[i]==='$' || text.startsWith('\\[',i) || text.startsWith('\\(',i) || (text[i]==='\\' && at(/\\begin\{(?:equation\*?|align\*?|alignat\*?|gather\*?|multline\*?|CD)\}/y,text,i))) {
        const start=i;
        let left=text[i]==='$'?(text[i+1]==='$'?'$$':'$'):text.slice(i,i+2), right=left;
        if(left==='\\[')right='\\]';else if(left==='\\(')right='\\)';
        if(text.startsWith('\\begin',i)){left=at(/\\begin\{[^}]+\}/y,text,i)[0];right=left.replace('begin','end');}
        i+=left.length;
        while(i<text.length && !text.startsWith(right,i)){if(text[i]==='\\' && !text.startsWith(right,i))i+=2;else i++;}
        if(i<text.length)i+=right.length;
        append(text.slice(start,i));continue;
      }
      if(text[i]==='\n') {let end=i;while(text[end]==='\n'||text[end]==='\r'||text[end]===' '||text[end]==='\t')end++;if(text.slice(i,end).split('\n').length>2 && !inline)flush();else append(' ');i=end;continue;}
      if(text[i]==='{'){const value=group();parse(value||'',target(),true);continue;}
      if(text[i]==='}'){i++;continue;}
      if(text[i]!=='\\'){const start=i;while(i<text.length && !/[\\$%\n{}]/.test(text[i]))i++;append(text.slice(start,i).replace(/~/g,'\u00a0').replace(/---/g,'—').replace(/--/g,'–'));continue;}
      i++;
      const commandStart=i-1;
      // TeX text accents, including braced and unbraced forms.
      const accents={'"':'\u0308',"'":'\u0301','`':'\u0300','^':'\u0302','~':'\u0303','=':'\u0304','.':'\u0307','c':'\u0327','v':'\u030c','u':'\u0306','H':'\u030b','r':'\u030a','k':'\u0328'};
      const accent=text[i];
      if(Object.hasOwn(accents,accent)&&(!/[a-zA-Z]/.test(accent)||!/[a-zA-Z]/.test(text[i+1]||''))){
        i++;whitespace();
        const base=text[i]==='{'?group():text.startsWith('\\i',i)?(i+=2,'i'):text.startsWith('\\j',i)?(i+=2,'j'):text[i++];
        if(base)append((base+accents[accent]).normalize('NFC'));
        continue;
      }
      const match=at(/[a-zA-Z]+\*?/y,text,i);
      if(!match){const symbol=text[i++];append(symbol==='\\'?' ':symbol==='%'?'%':symbol==='&'?'&':symbol==='$'?'$':symbol==='-'?'\u00ad':symbol||'');continue;}
      const command=match[0].replace(/\*$/,'');i+=match[0].length;
      if(['newcommand','renewcommand','providecommand','DeclareMathOperator'].includes(command)) {group();while(true){whitespace();if(text[i]!=='[')break;group('[',']');}group();continue;}
      if(['label','index','bibliographystyle','bibliography'].includes(command)){group();continue;}
      // Table-of-contents writes are metadata, not visible prose or headings.
      if(command==='addcontentsline'){group();group();group();continue;}
      if(command==='addtocontents'){group();group();continue;}
      // Running page headers are print metadata, not reader content.
      if(['chaptermark','sectionmark','subsectionmark','markright'].includes(command)){group();continue;}
      if(command==='markboth'){group();group();continue;}
      // Suppress only the internal equation-label bookkeeping block, not arbitrary TeX.
      if(command==='makeatletter'){
        const bookkeeping=/^(?:\s|%[^\n]*\n)*\\protected@edef\s*\\@currentlabel\s*\{\s*\\p@equation\s*\\theequation\s*\}(?:\s|%[^\n]*\n)*\\ifdefined\s*\\theHequation(?:\s|%[^\n]*\n)*\\edef\s*\\@currentHref\s*\{\s*equation\.\\theHequation\s*\}(?:\s|%[^\n]*\n)*\\fi(?:\s|%[^\n]*\n)*(?:\\label\s*\{[^{}\r\n]+\}(?:\s|%[^\n]*\n)*)?\\makeatother\b/.exec(text.slice(i));
        if(bookkeeping){i+=bookkeeping[0].length;continue;}
      }
      if(command==='phantomsection'||command==='FloatBarrier')continue;
      // Print-only page-space reservations (needspace package) have one length argument.
      if(command==='Needspace'||command==='needspace'){group();continue;}
      // Print-only length assignments (e.g. tabcolsep in comparison tables).
      if(['setcounter','addtocounter','setlength','addtolength'].includes(command)){group();group();continue;}
      if(['stepcounter','refstepcounter'].includes(command)){group();continue;}
      if(['noindent','indent','smallskip','medskip','bigskip','newpage','clearpage','centering','raggedright','raggedleft','begingroup','endgroup'].includes(command))continue;
      if(command==='texorpdfstring') {
        const visible=group()||'';group();
        parse(visible,target(),true);continue;
      }
      if(['chapter','section','subsection','subsubsection','paragraph'].includes(command)) {
        whitespace();if(text[i]==='[')group('[',']');const title=group()||'';
        if(inline){parse(title,root,true);continue;}
        flush();const heading=document.createElement(command==='chapter'?'h2':command==='section'?'h3':'h4');mark(heading,commandStart);parse(title,heading,true);parent().append(heading);continue;
      }
      if(command==='begin'||command==='end') {
        const env=group()||'';whitespace();const title=text[i]==='['?group('[',']'):null;
        if(command==='begin'&&['tabular','tabular*'].includes(env)){
          if(env==='tabular*')group();
          group(); // Column specifications are layout metadata, not cell text.
          const token=/\\(begin|end)\{tabular\*?\}/g;token.lastIndex=i;
          let nesting=1, end=text.length, after=text.length, next;
          while((next=token.exec(text))){
            nesting+=next[1]==='begin'?1:-1;
            if(nesting===0){end=next.index;after=token.lastIndex;break;}
          }
          if(!inline)flush();tablePreview(text.slice(i,end),inline?root:parent());i=after;continue;
        }
        // A print-only minipage keeps a drawing and caption on one PDF page.
        // Consume its optional positioning/height arguments and mandatory width,
        // without inserting layout syntax or changing the center plot anchor.
        if(env==='minipage'){
          if(command==='begin'){
            whitespace();
            while(text[i]==='['){group('[',']');whitespace();}
            group();
          }
          continue;
        }
        if(inline)continue;
        flush();
        if(command==='end'){
          if(parents.length>1){
            const closed=parents.pop();
            if(env==='center'&&complexExpAnchors.has(closed)&&!fragment.querySelector('[data-plot-id="am1_19_complex_exp.html"]')){
              addAtlasPlotHost(parent(),'am1_19_complex_exp.html',moduleId,'atlas');
            }
          }
          continue;
        }
        if(['tikzpicture','tikzcd','picture'].includes(env)){
          const closing='\\end{'+env+'}', end=text.indexOf(closing,i);
          i=end<0?text.length:end+closing.length;
          const figure=document.createElement('figure');figure.className='preview-figure atlas-tikz-preview';
          const figureSource=text.slice(commandStart,i);
          parent().append(figure);loadTikzFigure(figure,figureSource,moduleId);
          // AM1-19: bind only the canonical Euler diagram, after its caption.
          if(end>=0&&env==='tikzpicture'&&atlasPlotModuleId(moduleId)==='AM1-19'&&
            figureSource.includes('node[above left] {$e^{it}$};')&&
            figureSource.includes('node[above right] {$e^{u+it}$};')){
            complexExpAnchors.add(parent());
          }
          continue;
        }
        if(['lstlisting','verbatim'].includes(env)){
          const end=text.indexOf('\\end{'+env+'}',i);
          const code=document.createElement('pre');code.className='preview-listing';code.textContent=text.slice(i,end<0?text.length:end);
          i=end<0?text.length:end+env.length+6;
          if(env==='lstlisting'){
            const source=code.textContent;
            addAtlasPlot(parent(),source,moduleId);
            if(/(?:language\s*=\s*Python|style\s*=\s*python)\b/i.test(title||'')){
              code.replaceChildren();colorPythonListing(code,source);
            }
          }
          const details=document.createElement('details');
          details.className='preview-code-details';
          const summary=document.createElement('summary');
          summary.textContent='Pokaż kod';
          details.addEventListener('toggle',()=>{
            summary.textContent=details.open?'Zwiń kod':'Pokaż kod';
          });
          details.append(summary,code);
          parent().append(details);continue;
        }
        const block=document.createElement('div');block.className='preview-block';
        mark(block,commandStart);
        const semantic=environments.get(env.replace(/\*$/,''));
        if(semantic){
          block.dataset.environmentKind=semantic.kind;
          if(semantic.kind!=='proof')block.classList.add('preview-statement');
          const label=document.createElement('strong');label.className='preview-block-title';
          label.textContent=semantic.label+(title?' — ':'');
          if(title)parse(title,label,true);
          block.append(label);
        }
        parent().append(block);parents.push(block);continue;
      }
      if(command==='item'){if(!inline)flush();whitespace();const label=text[i]==='['?group('[',']'):'•';append((label||'•')+' ');continue;}
      if(['small','footnotesize','scriptsize','normalsize','large'].includes(command))continue;
      if(command==='includegraphics'){
        whitespace();if(text[i]==='[')group('[',']');
        const filename=(group()||'').trim();
        const figure=document.createElement('figure');figure.className='preview-figure';
        if(filename==='am2_22_implicit_static.png'){
          const image=document.createElement('img');
          image.alt='Dwutorus i przekrój płaszczyzną';
          image.style.cssText='max-width:100%;height:auto;display:block;margin:auto';
          image.src='/api/graphics/'+encodeURIComponent(filename);
          image.addEventListener('error',()=>{figure.textContent='Nie udało się wczytać rysunku: '+filename;});
          figure.append(image);
        }else{figure.textContent='Rysunek niezarejestrowany: '+filename;}
        if(inline)root.append(figure);else{flush();parent().append(figure);}
        continue;
      }
      if(command==='caption'){const caption=document.createElement('p');caption.className='preview-caption';parse(group()||'',caption,true);flush();parent().append(caption);continue;}
      if(['emph','textit','textbf','texttt','textrm','textnormal','underline','footnote'].includes(command)) {
        const value=group()||'', el=document.createElement(command==='textbf'?'strong':command==='emph'||command==='textit'?'em':command==='texttt'?'code':'span');
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P1-06'){const id=value.replace(/\\_/g,'_');if(ATLAS_AM2_PLOTS['P1-06'].includes(id)){flush();addAtlasPlotHost(parent(),id,moduleId,'atlas');continue;}}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-08' && value.replace(/\\_/g,'_')==='rp3_08_girsanov.html'){flush();addAtlasPlotHost(parent(),'rp3_08_girsanov.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-09' && value.replace(/\\_/g,'_')==='rp3_09_cameron_martin.html'){flush();addAtlasPlotHost(parent(),'rp3_09_cameron_martin.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-10' && value.replace(/\\_/g,'_')==='rp3_10_levy.html'){flush();addAtlasPlotHost(parent(),'rp3_10_levy.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-11' && value.replace(/\\_/g,'_')==='rp3_11_poisson_measure.html'){flush();addAtlasPlotHost(parent(),'rp3_11_poisson_measure.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-12' && value.replace(/\\_/g,'_')==='rp3_12_jump_ito.html'){flush();addAtlasPlotHost(parent(),'rp3_12_jump_ito.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-13' && value.replace(/\\_/g,'_')==='rp3_13_jump_ou.html'){flush();addAtlasPlotHost(parent(),'rp3_13_jump_ou.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-15' && value.replace(/\\_/g,'_')==='rp3_15_wiener_functionals.html'){flush();addAtlasPlotHost(parent(),'rp3_15_wiener_functionals.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-16' && value.replace(/\\_/g,'_')==='rp3_16_wick_rotation.html'){flush();addAtlasPlotHost(parent(),'rp3_16_wick_rotation.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-07' && value.replace(/\\_/g,'_')==='rp3_07_feynman_kac.html'){flush();addAtlasPlotHost(parent(),'rp3_07_feynman_kac.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-06' && value.replace(/\\_/g,'_')==='rp3_euler_maruyama.html'){flush();addAtlasPlotHost(parent(),'rp3_euler_maruyama.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-05' && value.replace(/\\_/g,'_')==='rp3_05_geometric_brownian.html'){flush();addAtlasPlotHost(parent(),'rp3_05_geometric_brownian.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='P3-04' && value.replace(/\\_/g,'_')==='rp3_ito_stratonovich.html'){flush();addAtlasPlotHost(parent(),'rp3_ito_stratonovich.html',moduleId,'atlas');continue;}
        if(command==='texttt' && !inline && atlasPlotModuleId(moduleId)==='AT-26'){const id=value.replace(/\\_/g,'_');if(['at_25_vanishing_cycle.html','at_25_root_monodromy.html'].includes(id)){flush();addAtlasPlotHost(parent(),id,moduleId,'atlas');continue;}}
        if(command==='footnote')el.className='preview-footnote';parse(value,el,true);append(el);continue;
      }
      if(['ref','eqref','pageref','autoref','nameref','cref','Cref','vref','Vref','atlasref'].includes(command)) {
        const label=group()||'', title=command==='atlasref'?group():null;
        const labels=command==='atlasref'?[label]:label.split(',').map(value=>value.trim()).filter(Boolean);
        labels.forEach((value,index)=>{if(index)append(', ');append(createReferenceLink(value,moduleId,{caption:title,command}));});continue;
      }
      // hyperref uses one optional label and a mandatory, formatted caption.
      if(command==='hyperref'){
        const checkpoint=i, label=group('[',']'), caption=label===null?null:group();
        if(label!==null&&label.trim()&&caption!==null){
          const link=createReferenceLink(label.trim(),moduleId,{caption:caption||null,command});
          if(caption){link.replaceChildren();parse(caption,link,true);}
          append(link);continue;
        }
        // Preserve unsupported/malformed forms instead of swallowing prose.
        i=checkpoint;
      }
      if(command==='href'){group();const value=group()||'';parse(value,target(),true);continue;}
      if(command==='url'){append(group()||'');continue;}
      if(['LaTeX','TeX','ldots','dots','quad','qquad','hfill','par'].includes(command)){if(command==='par'&&!inline)flush();else append(command==='LaTeX'?'LaTeX':command==='TeX'?'TeX':command==='dots'||command==='ldots'?'…':' ');continue;}
      // Unsupported commands remain visible, rather than silently dropping content.
      append('\\'+match[0]);
    }
  }
  parse(source.replace(/\r\n/g,'\n'),fragment);
  container.replaceChildren(fragment);
  appendAtlasChapterPlots(container,source,moduleId);
}

// Only explicitly registered repository figures can be opened.
// TeX listings are inspected for a literal identifier, never evaluated.
const ATLAS_AM2_PLOTS=Object.freeze({
  "AGRF-02":["gw_37_bfs_dfs_archive.html","gw_topological.html","gw_37_tarjan_low.html"],
  "AGRF-03":["gw_bst.html"],
  "AGRF-04":["gw_02_red_black.html"],
  "AGRF-05":["gw_44_avl_rotations.html"],
  "AGRF-07":["gw_dijkstra.html","gw_38_bellman_ford.html","gw_38_floyd_warshall.html"],
  "AGRF-08":["gw_astar.html"],
  "AGRF-09":["gw_39_prim.html","gw_39_kruskal_archive.html"],
  "AGRF-10":["gw_46_blossom_contraction.html"],
  "AGRF-11":["gw_maxflow.html","gw_40_edmonds_karp.html","gw_40_dinic.html"],
  "DGR-05":["gw_16_skeleton_homology.html"],
  "DGR-08":["dg_18_reeb_torus.html"],
  "DGR-09":["gw_15_morse_collapse.html"],
  "GRF-01":["gw_01_havel.html","gw_01_graph_products.html"],
  "GRF-02":["gw_02_prufer.html","gw_02_fundamental_cycles_archive.html","gw_02_trees_forests.html","gw_02_rooted_tree.html","gw_02_bridges.html"],
  "GRF-03":["gw_45_tournament_path.html"],
  "GRF-04":["gw_03_euler_hamilton.html","gw_03_hierholzer.html"],
  "GRF-06":["gw_05_konig.html","gw_matching.html","gw_05_hall.html"],
  "GRF-08":["gw_05_hamilton.html","gw_05_dirac.html"],
  "GRF-12":["gw_12_tutte.html"],
  "GRF-14":["gw_10_minor.html"],
  "GRF-19":["gw_08_cycle_spectrum.html","gw_08_kirchhoff.html","gw_08_hodge.html"],
  "GRF-20":["gw_43_random_walk.html"],
  "GW-22":["gw_22_hopf_link.html"],
  "TGRF-02":["aa_07_cayley.html"],
  "TGRF-04":["gw_09_planar_faces_archive.html"],
  "TGRF-05":["gw_coloring.html","gw_10_kuratowski.html"],
  "TGRF-07":["gw_11_planar_dual.html"],
  "TGRF-08":["gw_13_annulus.html","gw_13_genus2.html"],
  "TGRF-13":["gw_21_satellite.html","gw_21_jsj_graph.html","gw_21_jsj_loop.html"],
  "TGRF-16":["d4_e8.html","gw_25_kirby_basis_archive.html","gw_23_plumbing_chain_archive.html"],
  "TWZ-01":["gw_18_mirror.html","gw_18_torus_knots_links_archive.html"],
  "TWZ-02":["gw_02_reidemeister.html"],
  "TWZ-03":["gw_18_borromean.html"],
  "TWZ-04":["gw_18_fox.html","gw_18_wirtinger.html"],
  "TWZ-05":["gw_18_hopf_surface.html","gw_04_seifert.html"],
  "TWZ-07":["gw_18_kauffman.html"],
  "TWZ-08":["gw_19_tait_checkerboard.html","gw_19_tait_duality_archive.html"],
  "TWZ-10":["gw_18_braid_closure.html"],
  "TWZ-13":["gw_20_tubular_trefoil.html","gw_20_dehn_slope.html"],
  "TWZ-14":["gw_20_figure_eight.html"],
  "TWZ-19":["gw_22_connected_sum.html"],
  "GLR-06":["aa_26_cover.html","at_circle_cover_helix.html"],
  "GLR-09":["lie_01_weyl_reflections_archive.html"],
  "TR-17":["lie_sl2_weights.html"],
  "TR-18":["lie_10_sl3_symmetric_weights_archive.html"],
  "KAT-03":["kat_iloraz.html"],
  "LIE-01":["lie_01_rank_two_roots_archive.html","lie_01_weyl_reflections_archive.html","lie_01_dynkin_archive.html"],
  "LIE-10":["lie_10_sl3_symmetric_weights_archive.html"],
  "OP-09":["op_09_resolvent_norm_archive.html","op_09_spectral_power_norms_archive.html"],
  "OP-12":["op_12_dunford_contours_static.html"],
  "OP-21":["op_21_nevanlinna_pick_archive.html"],
  "AZ1-03":["az1_03_exp_modulus.html","az1_03_trig_modulus.html","az1_03_log_modulus.html","az1_03_power_modulus.html","az1_03_inverse_modulus.html","az1_03_arcosh_modulus.html"],
  "ME-06":["me_06_quadratic_simple_archive.html"],
  "ME-17":["me_17_lebesgue_decomposition_archive.html"],
  "TG-03":["tg_03_biquadratic_lattice_archive.html"],
  "TG-09":["tg_09_cyclotomic_eight_archive.html"],
  "TG-10":["tg_10_frobenius_f8_archive.html"],
  "TG-11":["tg_11_pentagon_construction_archive.html"],
  "TG-12":["tg_12_cubic_discriminant_archive.html"],
  "PDE-24":["pde_24_burgers_riemann_archive.html"],
  "PDE-25":["pde_25_blowup_archive.html"],
  "PDE-27":["pde_27_fisher_wave_archive.html"],
  "PDE-29":["pde_29_obstacle_archive.html"],
  "PDE-30":["pde_30_homogenization_archive.html"],
  "PDE-03":["pde_03_disk_dirichlet_archive.html"],
  "PDE-04":["pde_04_heat_modes_archive.html"],
  "PDE-05":["pde_05_wave_modes_archive.html"],
  "PDE-18":["pde_18_square_membrane_archive.html"],
  "ALG-04":["alg_04_elliptic_group_archive.html","ag_surface_degeneration.html"],
  "ALG-12":["alg_12_double_fiber_archive.html"],
  "ALG-19":["alg_19_torsion_archive.html"],
  "ALG-21":["alg_21_lattice_points_archive.html","alg_21_toric_singularities_archive.html"],
  "ALG-24":["alg_24_torus_orbits_archive.html"],
  'ALG-16':['alg_16_segre_chart_archive.html'],
  "AM1-03":["am1_03_nested_intervals_archive.html"],
  "AM1-08":["am1_08_tail_bounds_archive.html"],
  "AM1-15":["am1_15_continuity_archive.html","am1_15_square_inverse_archive.html"],
  "AM1-16":["am1_16_uniform_continuity_archive.html"],
  "AM1-18":["am1_18_function_powers_archive.html"],
  "AM1-21":["am1_21_secant_archive.html","am1_21_discontinuous_derivative_archive.html"],
  "AM1-22":["am1_22_mean_value_archive.html"],
  "AM1-23":["am1_23_higher_derivatives_archive.html"],
  "AM1-24":["am1_24_taylor_exp_archive.html"],
  "AM1-25":["am1_25_cubic_extrema_archive.html"],
  "AM1-30":["am1_30_riemann_darboux_archive.html"],
  "AM1-34":["am1_34_integral_applications_archive.html"],
  "AM1-36":["am1_36_lebesgue_concentration_archive.html"],
  "AM2-38":["am2_38_oriented_form_archive.html"],
  "GMT-06":["gmt_03_cantor_iterations_archive.html","gmt_03_koch.html","gmt_03_sierpinski.html"],
  'AM1-05':['am1_05_complex_product_archive.html'],
  'AM1-06':['am1_06_sequence_archive.html'],
  'AM1-10':['am1_10_rearrangements_archive.html'],
  'AM1-26':['am1_26_jensen_archive.html'],
  'ALG-18':['alg_18_saddle_section_archive.html'],
  'AM1-37':['am1_37_quadrature_archive.html'],
  'AM2-12':['am2_12_bernstein_archive.html','am2_12_runge_archive.html'],
  'ALG-01':['ag_01_przeciecia.html'],
"ALG-02":["ag_02_domkniecie.html","ag_03_bezout.html"],
"ALG-03":["ag_01_stozek_styczny.html","ag_02_normalizacja.html"],
"ALG-05":["alg_05_exceptional_curve_chain.html","ag_01_rozdmuchanie.html","ag_02_wezel.html","ag_03_ostrze.html","ag_03_powierzchnia_osobliwa.html"],
  'LIE-05':['lie_sl2_weights.html'],
  'LA-09':['al_09_quadratic_forms.html'],
  'LA-17':['al_17_gershgorin.html'],
  'HA-02':['ha_dirichlet.html','ha_gibbs.html'],
  'HA-03':['ha_fourier_fejer.html'],
  'HA-06':['dt_dirac_comb.html'],
  'DT-05':['dt_heaviside.html'],
  'DT-07':['dt_convolution.html','dt_regularization.html'],
  'DT-08':['dt_surface_jump.html'],
  'DT-10':['dt_modulation.html'],
  'DT-15':['dt_15_radial_disk_static.html'],
  'DT-16':['dt_16_paley_wiener_static.html'],
  'DT-23':['dt_wavefront.html'],
  'AT-10':["at_10_nerve.html","at_10_hawaiian_earring.html","at_10_solenoid.html"],
  'FA-12':["af_12_norms.html"],
  'FA-13':["af_13_projection.html"],
  'FA-14':["af_26_convexity.html","af_26_smoothness.html"],
  'FA-06':["af_06_hahn_banach.html"],
  'FA-07':["af_07_polar.html","af_07_separation.html"],
  'FA-09':["af_09_krein_milman.html"],
  'AA-25':["aa_25_cube.html","aa_25_diagonals.html"],
  'AA-26':["aa_26_quaternions.html","aa_26_cover.html"],
  'AA-06':["aa_06_semidirect.html"],
  'AA-07':["aa_07_cayley.html","aa_07_decomposition.html"],
  'AA-02':'aa_02_cosets.html',
  'AA-03':'aa_03_dihedral.html',
  'AZ1-47':["az1_47_gamma.html","az1_47_beta.html","az1_47_reciprocal_gamma.html","az1_47_digamma.html","az1_47_polygamma.html"],
  'AZ1-48':["az1_48_zeta.html","az1_48_hurwitz.html","az1_48_eta.html","az1_48_xi.html"],
  'AZ1-49':["az1_49_theta1.html","az1_49_theta2.html","az1_49_theta3.html","az1_49_theta4.html","az1_49_wp.html","az1_49_sn.html","az1_49_cn.html","az1_49_dn.html"],
  'AZ1-50':["az1_50_lambert0.html","az1_50_lambertm1.html","az1_50_airy_ai.html","az1_50_airy_bi.html","az1_50_bessel.html","az1_50_polylog.html","az1_50_gauss.html","az1_50_kummer.html"],
  'AM1-19':'am1_19_complex_exp.html',
  'P1-06':["rp1_06_bernoulli.html","rp1_06_binomial.html","rp1_06_geometric.html","rp1_06_negative_binomial.html","rp1_06_hypergeometric.html","rp1_06_poisson.html","rp1_06_uniform.html","rp1_06_exponential.html","rp1_06_normal.html","rp1_06_gamma.html","rp1_06_chi_square.html","rp1_06_beta.html","rp1_06_student.html","rp1_06_cauchy.html","rp1_06_lognormal.html","rp1_06_fisher.html","rp1_06_weibull.html","rp1_06_laplace.html","rp1_06_pareto.html"],
  'P1-07':'rp1_07_convergence.html',
  'P1-08':'rp1_08_lln.html',
  'P1-09':'rp1_09_clt.html',
  'P1-10':'rp1_10_conditional_projection.html',
  'P1-12':'rp1_12_markov.html',
  'P1-13':'rp1_13_stopping_time.html',
  'P1-14':'rp1_14_martingale_transform.html',
  'P2-04':'rp2_04_poisson.html',
  'P2-05':'rp2_05_markov.html',
  'P2-06':'rp2_06_gaussian.html',
  'P2-07':'rp2_07_wiener.html',
  'P2-08':'rp2_08_brownian.html',
  'P2-10':'rp2_10_branching.html',
  'P2-13':'rp2_13_covariation.html',
  'P2-14':'rp2_14_compensation.html',
  'AM2-01':'am2_01_norm_balls.html',
  'AM2-08':'am2_08_peaks.html',
  'AM2-09':'am2_09_sums.html',
  'AM2-11':'am2_36_geometric.html',
  'AM2-13':'am2_11_paths.html',
  'AM2-14':'am2_12_direction.html',
  'AM2-15':Object.freeze(['am2_13_frechet.html','am2_15_tangent_plane.html']),
  'AM2-16':'am2_14_remainder.html',
  'AM2-17':'am2_15_mixed.html',
  'AM2-18':'am2_16_taylor.html',
  'AT-23':Object.freeze(['at_22_compact_support.html','at_22_borel_moore.html']),
    'AT-25':Object.freeze(['at_24_cone_perversity.html']),
    'AT-31':Object.freeze(['at_30_tubular_neighborhood.html','at_30_transversality.html']),
    'AT-30':Object.freeze(['at_29_inverse_limit.html','at_29_suspension.html']),
    'AT-29':Object.freeze(['at_28_blowup_directions.html','at_28_blowup_intersection.html']),
    'AT-28':Object.freeze(['at_27_punctured_disk.html','at_27_compact_support.html']),
    'AT-27':Object.freeze(['at_26_legendre_periods.html','at_26_legendre_monodromy.html']),
    'AT-26':Object.freeze(['at_25_vanishing_cycle.html','at_25_root_monodromy.html']),
  'AT-22':'at_21_annulus_field.html',
  'AT-21':'at_20_morse_flow.html',
  'AT-20':'at_19_fixed_index.html',
  'AT-19':'at_18_morse.html',
  'AT-18':'at_17_pontryagin_thom.html',
  'AT-13':'at_13_mobius.html',
  'AT-11':'at_11_intersection.html',
  'AT-09':'at_09_periods.html',
  'AT-08':'at_08_cup.html',
  'AT-07':'at_07_hopf.html',
  'GMK-60':'at_07_hopf.html',
  'AT-06':'at_06_degree.html',
  'AT-05':'at_05_homology.html',
  'AT-04':Object.freeze(['at_04_homotopy.html','at_04_covering.html','at_torus_retraction.html','at_annulus_retraction.html','at_circle_cover_helix.html']),
  'LA-25':'alg_22_grassmann.html',
  'LA-20':'alg_17_jordan.html',
  'LA-15':Object.freeze(['alg_15_qr.html','alg_15_svd.html']),
  'LA-14':'alg_14_eigenvectors.html',
  'LA-13':Object.freeze(['alg_13_projection.html','alg_13_gram_schmidt.html']),
  'AM2-20':Object.freeze(['am2_17_saddle.html','am2_20_hessian.html']),
  'AM2-21':'am2_18_inverse.html',
  'AM2-22':Object.freeze(['am2_19_implicit.html','am2_22_local_implicit.html']),
  'AM2-23':'am2_20_rank.html',
  'AM2-25':'am2_21_tangent.html',
  'AM2-26':Object.freeze(['am2_22_constrained.html','am2_26_lagrange.html']),
  'AM2-27':'am2_23_gradient.html',
  'AM2-28':Object.freeze(['am2_28_darboux.html','am2_28_riemann.html']),
  'AM2-29':Object.freeze(['am2_29_lebesgue.html','am2_26_layers.html']),
  'AM2-30':Object.freeze(['am2_30_sections.html','am2_30_jacobian.html','am2_30_curvilinear_cells.html']),
  'AM2-31':'am2_27_tubes.html',
  'AM2-34':'am2_26_gram.html',
  'AM2-35':Object.freeze(['am2_29_arclength.html','am2_29_oscillations.html','am2_29_cantor.html']),
  'AM2-36':'am2_36_curtain.html',
  'AM2-37':Object.freeze(['am2_33_spherical_cap.html','am2_33_torus.html','am2_37_surface_projection.html','am2_37_density.html']),
  'AM2-39':Object.freeze(['am2_39_flux.html','am2_39_circulation.html','am2_39_two_paths_archive.html']),
  'AM2-40':Object.freeze(['am2_40_stokes.html','am2_40_gauss.html','am2_40_green.html','am2_40_divcurl.html'])
});
// These existing Atlas illustrations supplement the reader, rather than a
// listing in the manuscript. Require both the chapter ID and its source label.
const ATLAS_CHAPTER_PLOT_ANCHORS=Object.freeze({
  'FA-12':'sec:klasyczne-banach12',
  'FA-13':'sec:hilbert13',
  'FA-14':'sec:geometria26',
  'FA-06':'sec:hahn-banach',
  'FA-07':'sec:separacja-bipolarne',
  'FA-09':'sec:alaoglu-mackey',
  'AA-25':'aa:ch:finite-pgl2',
  'AA-26':'aa:ch:binary-polyhedral',
  'AA-06':'aa:ch:konstrukcje-grup',
  'AA-07':'aa:ch:grupy-wolne',
  'AA-02':'aa:ch:lagrange-ilorazy',
  'AA-03':'aa:ch:dzialania',
  'AT-22':'ch:poincare-hopf-v11',
  'AT-23':'ch:compact-bm-v11',
  'AT-25':'ch:ih-perverse-xiii',
  'AT-26':'ch:xiv-hodge-monodromia',
  'AT-27':'ch:xv-vhs-degeneracje',
  'AT-28':'ch:xvi-szesc-operacji',
  'AT-29':'ch:xvii-topologia-odmian',
  'AT-30':'ch:xviii-domkniecie',
  'AT-31':'ch:dodatek-geometria',
  // P1-06 uses only explicit inline anchors, never the chapter-end fallback.
  'P1-07':'ch:convergence',
  'P1-08':'ch:lln',
  'P1-09':'ch:clt',
  'P1-10':'ch:condexp',
  'P1-12':'ch:markov',
  'P1-13':'ch:filtracje',
  'P1-14':'ch:martyngaly'
});
const ATLAS_CHAPTER_PLOT_TITLES=Object.freeze({
  "rrz_14_resonance.html":"Rezonans wymuszonego oscylatora",
  "rrz_17_floquet.html":"Rozkład Floqueta układu skalarnego",
  "rrz_18_green.html":"Funkcja Greena dla zagadnienia Dirichleta",
  "rrz_19_sturm_modes.html":"Funkcje własne zagadnienia Sturma–Liouville'a",
  "rrz_20_bratu.html":"Dwa rozwiązania zagadnienia brzegowego",
  "rrz_22_imaginary_spectrum.html":"Ta sama linearyzacja, trzy portrety fazowe",
  "rrz_23_damped_pendulum.html":"Wahadło z tłumieniem i funkcja Lapunowa",
  "rrz_25_center_manifold.html":"Rozmaitość centralna i szybkie zanikanie odchylenia",
  "rrz_29_pendulum_separatrix.html":"Wahadło zachowawcze — poziomy energii",
  "rrz_31_adaptive_step.html":"Adaptacja kroku — estymator błędu",
  "rrz_32_multistep_modes.html":"Tłumienie dodatkowego modu metody wielokrokowej",
  "ru_01_rl_kernel.html":"Jądro całki Riemanna–Liouville'a",
  "ru_02_rl_caputo.html":"Pochodne Riemanna–Liouville'a i Caputo",
  "ru_03_gl_weights.html":"Wagi różnic Grünwalda–Letnikova",
  "ru_04_fractional_laplacian.html":"Ułamkowy laplasjan funkcji Gaussa",
  "ru_05_fractional_oscillator.html":"Oscylator ułamkowy",
  "ru_07_mittag_leffler.html":"Funkcja Mittag-Lefflera",
  "ru_11_subdiffusion.html":"Dyfuzja anomalna i klasyczna",
  "ru_12_gl_convergence.html":"Zbieżność aproksymacji Grünwalda–Letnikova",
  "rrz_02_logistic.html":"Równanie logistyczne",
  "rrz_28_hopf.html":"Bifurkacja Hopfa — postać normalna",
  "rrz_33_stiff.html":"Sztywny mod — trzy schematy",
  "rrz_33_oscillator.html":"Oscylator i metody symplektyczne",
  "rrz_34_bvp.html":"Różnice skończone — dokładny błąd",
  "gw_38_floyd_warshall.html":"Algorytm Floyda–Warshalla",
  "gw_12_tutte.html":"Wielomian Tutte’a — usuwanie i kontrakcja",
  "gw_15_morse_collapse.html":"Dyskretna teoria Morse’a — elementarne kolapsy",
  "gw_08_hodge.html":"Dyskretny rozkład Hodge’a na cyklu",
  "gw_43_random_walk.html":"Spacer losowy — trajektoria i rozkład stacjonarny",
  "gw_01_graph_products.html":"Iloczyny grafów ścieżkowych",
  "gw_44_avl_rotations.html":"Naprawa równowagi drzewa AVL",
  "gw_45_tournament_path.html":"Droga Hamiltona w turnieju",
  "gw_46_blossom_contraction.html":"Kontrakcja i rozwinięcie kwiatu",
  "gw_01_havel.html":"Algorytm Havela–Hakimiego",
  "gw_05_konig.html":"Twierdzenie Kőniga",
  "gw_08_cycle_spectrum.html":"Widmo laplasjanu cyklu i wektory własne",
  "gw_22_hopf_link.html":"Splot Hopfa i liczba splecenia",
  "gw_13_annulus.html":"Triangulacja pierścienia i graf dualny",
  "gw_13_genus2.html":"Triangulacja powierzchni rodzaju 2",
  "gw_16_skeleton_homology.html":"Homologia grafu a homologia kompleksu",
  "gw_20_figure_eight.html":"Węzeł ósemkowy 4₁",
  "gw_11_planar_dual.html":"Graf planarny i graf dualny",
  "gw_10_minor.html":"Konstruktor minorów grafu",
  "gw_18_borromean.html":"Pierścienie Borromeusza",
  "gw_18_hopf_surface.html":"Powierzchnia Seiferta splotu Hopfa",
  "gw_18_mirror.html":"Trójlistnik i odbicie lustrzane",
  "gw_18_braid_closure.html":"Domknięcie warkocza",
  "gw_18_fox.html":"Kolorowanie Foxa trójlistnika",
  "gw_18_wirtinger.html":"Prezentacja Wirtingera trójlistnika",
  "gw_18_kauffman.html":"Nawias Kauffmana trójlistnika",
  "gw_21_satellite.html":"Węzeł satelitarny — węzeł kablowy",
  "gw_22_connected_sum.html":"Suma spójna węzłów",
  "gw_21_jsj_graph.html":"Graf dualny rozkładu JSJ",
  "gw_21_jsj_loop.html":"Torus nierozdzielający i pętla grafu JSJ",
  "gw_20_tubular_trefoil.html":"Otoczenie tubularne trójlistnika",
  "gw_20_dehn_slope.html":"Meridian, długość i nachylenie chirurgii Dehna",
  "gw_38_bellman_ford.html":"Algorytm Bellmana–Forda",
  "gw_08_kirchhoff.html":"Twierdzenie macierzowo-drzewowe Kirchhoffa",
  "gw_10_kuratowski.html":"Twierdzenie Kuratowskiego",
  "gw_37_tarjan_low.html":"Mosty, punkty artykulacji i liczby low",
  "gw_05_hall.html":"Twierdzenie Halla",
  "gmk_44_quadrics_central.html":"Kwadryki centralne w przestrzeni",
  "gmk_44_quadrics_parabolic.html":"Stożek i paraboloidy",
  "gmk_44_quadrics_cylinders.html":"Walce jako przesunięcia stożkowych",
  "gmk_51_quadric_rulings.html":"Dwie rodziny prostych na kwadryce",
  "gmk_45_simplex_barycenter.html":"Czworościan, ściana i barycentrum",
  "gmk_48_desargues_space.html":"Przestrzenne twierdzenie Desargues’a",
  "gmk_11_sphere_arc_chord.html":"Łuk geodezyjny i cięciwa",
  "gmk_13_spherical_triangle.html":"Trójkąt sferyczny i jego płaszczyzny",
  "gmk_15_spherical_incircle.html":"Okrąg wpisany w trójkąt sferyczny",
  "gmk_16_spherical_polar.html":"Trójkąt i trójkąt polarny",
  "gmk_19_sphere_regular_tiles.html":"Podziały sfery przez wielościany",
  "gmk_34_hyperboloid_geodesic.html":"Geodezyjna na hiperboloidzie",
  "gmk_34_hyperboloid_projections.html":"Dwa rzuty hiperboloidy na dysk",
  "gmk_08_euler_ninepoints.html":"Prosta Eulera i okrąg dziewięciu punktów",
  "gmk_08_ceva_concurrence.html":"Twierdzenie Cevy w ruchu",
  "gmk_41_inversion_point.html":"Inwersja względem okręgu",
  "gmk_32_hyperbolic_parallel.html":"Trzy położenia prostych hiperbolicznych",
  "gmk_42_affine_shear.html":"Ścinanie afiniczne",
  "gmk_51_pascal_dynamic.html":"Twierdzenie Pascala na okręgu",
  "gmk_03_euclidean_triangle_centers.html":"Trójkąt euklidesowy — proste szczególne i ich przecięcia",
  "gmk_13_spherical_triangle_centers.html":"Trójkąt sferyczny — proste szczególne i ich przecięcia",
  "gmk_23_elliptic_triangle_centers.html":"Trójkąt eliptyczny — proste szczególne i środki",
  "gmk_35_hyperbolic_triangle_centers.html":"Trójkąt hiperboliczny — proste szczególne i środki",
  "gmk_18_spherical_ceva_menelaus.html":"Sferyczne twierdzenia Cevy i Menelaosa",
  "gmk_28_elliptic_ceva_menelaus.html":"Eliptyczne twierdzenia Cevy i Menelaosa",
  "gmk_37_hyperbolic_ceva_menelaus.html":"Hiperboliczne twierdzenia Cevy i Menelaosa",
  "gmk_15_spherical_circumcircle.html":"Trójkąt sferyczny — okrąg opisany i środki antypodalne",
  "gmk_21_antipodal_quotient.html":"Płaszczyzna eliptyczna: dwa antypody i jeden punkt",
  "gmk_33_horocycle_limit.html":"Horocykl jako granica okręgów (dwa modele)",
  "gmk_44_cone_sections.html":"Przekroje płaskie stożka podwójnego",
  "gmk_51_conic_charts.html":"Jedna stożkowa rzutowa w trzech mapach afinicznych",

  "kat_iloraz.html":"Funktor ilorazowy między kategoriami z jednym obiektem",
  "gw_19_tait_checkerboard.html":"Kolorowanie szachownicowe i grafy Taita",
  "gw_19_tait_duality_archive.html":"Graf planarny i jego graf dualny",
  "gw_23_plumbing_chain_archive.html":"Łańcuch plumbingowy i macierz przecięcia",
  "d4_e8.html":"Kraty A₄, D₄ i E₈: macierze przecięcia",
  "gw_25_kirby_basis_archive.html":"Rachunek Kirby’ego: zmiana bazy i macierz przecięcia",
  "gw_dijkstra.html":"Algorytm Dijkstry",
  "gw_astar.html":"Algorytmy A* i Dijkstry",
  "gw_coloring.html":"Kolorowanie zachłanne grafu",
  "gw_40_dinic.html":"Algorytm Dinica",
  "gw_40_edmonds_karp.html":"Algorytm Edmondsa–Karpa",
  "gw_maxflow.html":"Maksymalny przepływ i minimalny przekrój",
  "gw_matching.html":"Skojarzenia i ścieżki powiększające",
  "gw_topological.html":"Sortowanie topologiczne",
  "gw_05_hamilton.html":"Cykl Hamiltona",
  "gw_05_dirac.html":"Twierdzenie Diraca",
  "gw_03_euler_hamilton.html":"Euler a Hamilton",
  "gw_02_prufer.html":"Kod Prüfera",
  "gw_39_prim.html":"Algorytm Prima",
  "gw_bst.html":"Binarne drzewo poszukiwań (BST)",
  "gw_02_red_black.html":"Drzewa czerwono-czarne – wstawianie i usuwanie",
  "gw_02_trees_forests.html":"Drzewa, lasy i cykle",
  "gw_02_rooted_tree.html":"Drzewo ukorzenione",
  "gw_02_bridges.html":"Mosty i spójność",
  "gw_03_hierholzer.html":"Algorytm Hierholzera",
  "gw_02_fundamental_cycles_archive.html":"Cykle fundamentalne względem ustalonego drzewa rozpinającego",
  "gw_09_planar_faces_archive.html":"Ściany grafu planarnego i wzór Eulera",
  "gw_02_reidemeister.html":"Ruch Reidemeistera I",
  "gw_04_seifert.html":"Algorytm Seiferta — dyski i pasma",
  "gw_18_torus_knots_links_archive.html":"Węzły i sploty torusowe T(p,q)",
  "gw_37_bfs_dfs_archive.html":"Przeszukiwanie tego samego grafu wszerz i w głąb",
  "gw_39_kruskal_archive.html":"Kolejne etapy algorytmu Kruskala",
  "lie_01_dynkin_archive.html":"Diagramy Dynkina: A₄, B₄, C₄, D₄ i G₂",
  "lie_10_sl3_symmetric_weights_archive.html":"Wagi reprezentacji naturalnej sl₃ i jej potęg symetrycznych",
  "lie_01_rank_two_roots_archive.html":"Układy korzeni rzędu dwa: A₂, B₂ i G₂",
  "lie_01_weyl_reflections_archive.html":"Odbicia grupy Weyla typu A₂",
  "op_09_resolvent_norm_archive.html":"Widmo i norma rezolwenty macierzy trójkątnej",
  "op_09_spectral_power_norms_archive.html":"Promień spektralny i normy kolejnych potęg macierzy",
  "op_12_dunford_contours_static.html":"Rachunek Dunforda: dwa kontury wokół tego samego widma",
  "op_21_nevanlinna_pick_archive.html":"Interpolacja Nevanlinny–Picka: dwa węzły, dane 0 i w",
  "az1_03_exp_modulus.html":"Wykładnicza: moduł |exp(z)|",
  "az1_03_trig_modulus.html":"Moduły funkcji trygonometrycznych i hiperbolicznych",
  "az1_03_log_modulus.html":"Logarytm główny: moduł |Log(z)|",
  "az1_03_power_modulus.html":"Moduły potęg, pierwiastka głównego i odwrotności",
  "az1_03_inverse_modulus.html":"Moduły głównych gałęzi funkcji odwrotnych",
  "az1_03_arcosh_modulus.html":"Główna gałąź arcosh: moduł |arcosh(z)|",
  "me_06_quadratic_simple_archive.html":"Aproksymacja x² przez kwantyzację wartości funkcji",
  "me_17_lebesgue_decomposition_archive.html":"Rozkład Lebesgue’a: przykład z jednym atomem",
  "tg_03_biquadratic_lattice_archive.html":"Odpowiedniość Galois: kraty podgrup i ciał pośrednich",
  "tg_09_cyclotomic_eight_archive.html":"Automorfizmy ciała ósmych pierwiastków z jedynki",
  "tg_10_frobenius_f8_archive.html":"Orbity automorfizmu Frobeniusa w ciele ośmioelementowym",
  "tg_11_pentagon_construction_archive.html":"Konstrukcja pięciokąta foremnego krok po kroku",
  "tg_12_cubic_discriminant_archive.html":"Wyróżnik i położenie pierwiastków wielomianu X³ − 3X + q dla q rzeczywistego",
  "pde_24_burgers_riemann_archive.html":"Równanie Burgersa: fala uderzeniowa i fala rozrzedzeniowa",
  "pde_25_blowup_archive.html":"Eksplozja w skończonym czasie: stałe dane początkowe i p = 2",
  "pde_27_fisher_wave_archive.html":"Jawna fala biegnąca Fishera–KPP o prędkości 5/√6",
  "pde_29_obstacle_archive.html":"Obszar kontaktu: model z paraboliczną przeszkodą h−x² i f = 0",
  "pde_30_homogenization_archive.html":"Homogenizacja 1D: wariant z warunkami u(0)=0 i u(1)=1",
  "pde_03_disk_dirichlet_archive.html":"Zagadnienie Dirichleta na dysku: pojedynczy mod harmoniczny",
  "pde_04_heat_modes_archive.html":"Równanie ciepła: zanik dwóch modów na odcinku (0, π)",
  "pde_05_wave_modes_archive.html":"Równanie falowe: oscylacje dwóch modów na odcinku (0, π)",
  "pde_18_square_membrane_archive.html":"Mody własne membrany na kwadracie jednostkowym",
  "alg_04_elliptic_group_archive.html":"Dodawanie punktów krzywej eliptycznej: sieczna i styczna",
  "alg_12_double_fiber_archive.html":"Włókna x²=t nad parametrem rzeczywistym",
  "alg_19_torsion_archive.html":"Mnożenie przez n i jego jądro na torusie zespolonym",
  "alg_21_lattice_points_archive.html":"Punkty kratowe w powiększeniach wielokąta",
  "alg_05_exceptional_curve_chain.html":"Rozwiązanie stożka: krzywa wyjątkowa i porównanie łańcuchów",
  "am1_20_takagi.html":"Funkcja Takagiego: sumy częściowe",
  "gmt_03_koch.html":"Krzywa Kocha: etapy konstrukcji",
  "gmt_03_sierpinski.html":"Trójkąt Sierpińskiego: etapy konstrukcji",
  "alg_04_whitney_umbrella.html":"Parasol Whitneya: normalizacja i rzeczywiste przekroje",
  "alg_06_cayley_cubic.html":"Kubika Cayleya: cztery węzły i stożki styczne",
  "alg_21_toric_singularities_archive.html":"Powierzchnie xy = zⁿ: n = 2 to UW = V² z przykładu (x = U, y = W, z = V)",
  "alg_24_torus_orbits_archive.html":"Rzeczywiste orbity torusa o przeciwnych wagach",
  'alg_16_segre_chart_archive.html':'Zanurzenie Segre’a w rzeczywistej mapie afinicznej',
  "am1_03_nested_intervals_archive.html":"Zstępujące przedziały domknięte",
  "am1_08_tail_bounds_archive.html":"Kresy ogona ciągu",
  "am1_15_continuity_archive.html":"Ciągłość funkcji kwadratowej w punkcie",
  "am1_16_uniform_continuity_archive.html":"Ciągłość jednostajna: funkcje x i x²",
  "am1_15_square_inverse_archive.html":"Funkcja kwadratowa i jej funkcja odwrotna",
  "am1_18_function_powers_archive.html":"Zbieżność ciągu funkcji potęgowych",
  "am1_21_secant_archive.html":"Od siecznej do stycznej",
  "am1_22_mean_value_archive.html":"Twierdzenia o wartości średniej",
  "am1_23_higher_derivatives_archive.html":"Funkcja i jej pierwsze dwie pochodne",
  "am1_24_taylor_exp_archive.html":"Wielomiany Taylora funkcji wykładniczej",
  "am1_25_cubic_extrema_archive.html":"Ekstrema funkcji x³ − ax",
  "am1_21_discontinuous_derivative_archive.html":"Pochodna nieciągła w zerze",
  "am1_30_riemann_darboux_archive.html":"Sumy Riemanna i Darboux dla funkcji kwadratowej",
  "am1_34_integral_applications_archive.html":"Pole, długość łuku i objętość bryły obrotowej",
  "am1_36_lebesgue_concentration_archive.html":"Funkcje proste i koncentracja całki",
  "am2_38_oriented_form_archive.html":"Zorientowane pole równoległoboku",
  "am2_39_two_paths_archive.html":"Całki po dwóch drogach o wspólnych końcach",
  "gmt_03_cantor_iterations_archive.html":"Skończone etapy konstrukcji zbioru Cantora",
  'am1_05_complex_product_archive.html':'Mnożenie zespolone',
  'am1_06_sequence_archive.html':'Zbieżność ciągu 1/n do zera',
  'am1_10_rearrangements_archive.html':'Przestawienia szeregu',
  'am1_26_jensen_archive.html':'Nierówność Jensena',
  'alg_18_saddle_section_archive.html':'Rzeczywisty przekrój siodła',
  'am1_37_quadrature_archive.html':'Kwadratury dla funkcji wykładniczej',
  'am2_12_bernstein_archive.html':'Aproksymacja powierzchni wielomianami Bernsteina',
  'am2_12_runge_archive.html':'Zjawisko Rungego',
 "rtpc_bochner.html":"Całka Bochnera",
 "rtpc_lebesgue_stieltjes.html":"Całka Lebesgue’a–Stieltjesa",
 "rtpc_kh.html":"Podział cechowany Kurzweila–Henstocka",
 "it_riemann_stieltjes.html":"Sumy Riemanna–Stieltjesa",
 "kat_nerw.html":"Nerw kategorii porządku",
 "kat_yoneda.html":"Lemat Yonedy",
 "kat_inverse.html":"Granica odwrotna — zgodne reszty","kat_direct.html":"Kogranica diagramu zbiorów",
 "kat_pullback.html":"Iloczyn włóknisty","kat_pushout.html":"Koprodukt włóknisty","kat_equalizer.html":"Equalizator",
 "kat_adjunction.html":"Sprzężenie produkt–potęga",
 "kat_lokalizacja.html":"Lokalizacja kategorii",
  "kat_kan.html":"Lewe rozszerzenie Kana",
  "kat_15_monada.html":"Monada list",
  'ag_01_przeciecia.html':'Przecięcie sfery i płaszczyzny nad R',
  "az1_47_gamma.html":"Funkcja Gamma",
  "az1_47_beta.html":"Funkcja Beta",
  "az1_47_reciprocal_gamma.html":"Odwrotność funkcji Gamma",
  "az1_47_digamma.html":"Funkcja digamma",
  "az1_47_polygamma.html":"Funkcja poligamma",
  "az1_48_zeta.html":"Funkcja dzeta Riemanna",
  "az1_48_hurwitz.html":"Funkcja dzeta Hurwitza",
  "az1_48_eta.html":"Funkcja eta Dirichleta",
  "az1_48_xi.html":"Funkcja xi Riemanna",
  "az1_49_theta1.html":"Funkcja theta 1",
  "az1_49_theta2.html":"Funkcja theta 2",
  "az1_49_theta3.html":"Funkcja theta 3",
  "az1_49_theta4.html":"Funkcja theta 4",
  "az1_49_wp.html":"Funkcja Weierstrassa",
  "az1_49_sn.html":"Funkcja sn Jacobiego",
  "az1_49_cn.html":"Funkcja cn Jacobiego",
  "az1_49_dn.html":"Funkcja dn Jacobiego",
  "az1_50_lambert0.html":"Funkcja Lamberta W₀",
  "az1_50_lambertm1.html":"Funkcja Lamberta W₋₁",
  "az1_50_airy_ai.html":"Funkcja Airy’ego Ai",
  "az1_50_airy_bi.html":"Funkcja Airy’ego Bi",
  "az1_50_bessel.html":"Funkcja Bessela",
  "az1_50_polylog.html":"Polilogarytm",
  "az1_50_gauss.html":"Funkcja hipergeometryczna Gaussa",
  "az1_50_kummer.html":"Funkcja hipergeometryczna Kummera",
  'at_torus_retraction.html':'Retrakcja pełnego torusa na okrąg centralny',
  'at_annulus_retraction.html':'Silna retrakcja deformacyjna pierścienia',
  'at_circle_cover_helix.html':'Nakrycie uniwersalne okręgu — linia śrubowa',
  'ag_surface_degeneration.html':'Degeneracja powierzchni xy=t',
  'lie_sl2_weights.html':'Wagi reprezentacji sl₂',
  'dt_dirac_comb.html':'Grzebień Diraca i jego transformata',
  'dt_convolution.html':'Splot funkcji charakterystycznych przedziału [-1,1]',
  'dt_regularization.html':'Regularyzacja funkcji nieciągłej',
  'dt_surface_jump.html':'Skok powierzchniowy na okręgu',
  'dt_03_delta.html':"Aproksymacja delty Diraca",
  'dt_03_oscillations.html':"Zbieżność dystrybucyjna funkcji oscylujących",
  'dt_03_cauchy_pv.html':"Wartość główna Cauchy’ego",
  'dt_heaviside.html':'Pochodna funkcji Heaviside’a',
  'dt_modulation.html':'Modulacja i przesunięcie widma',
  "al_02_quotient.html":"Warstwy przestrzeni ilorazowej ℝ²/W",
  "al_03_kernel_image.html":"Jądro, obraz i rząd odwzorowania liniowego",
  "al_04_change_basis.html":"Jeden wektor w dwóch bazach",
  "al_06_determinant.html":"Wyznacznik: pole, orientacja i degeneracja",
  "al_21_matrix_exp.html":"Wykładnicza macierzy i przepływ liniowy",
  "al_27_two_reflections.html":"Złożenie dwóch odbić w płaszczyźnie",
  "al_27_spin2_cover.html":"Dwukrotne nakrycie Spin(2) → SO(2)",
  'al_09_quadratic_forms.html':'Geometria form kwadratowych — poziomice i osie własne',
  'al_17_gershgorin.html':'Koła Gerszgorina',
  "ha_03_kernels.html":"Jądra Fejéra i Poissona na wspólnej skali",
  "ha_03_three_methods.html":"Porównanie sum częściowych, średnich Fejéra i sum Abela",
  "ha_06_rectangular_fourier.html":"Prostokątne sumy Fouriera na torusie",
  "ha_07_dft.html":"Sygnał i dyskretna transformata Fouriera",
  "ha_09_maximal.html":"Funkcja maksymalna Hardy’ego–Littlewooda dla przedziału",
  "ha_12_hilbert.html":"Transformacja Hilberta funkcji charakterystycznej",
  "ha_14_calderon_zygmund.html":"Dyadyczny rozkład Calderóna–Zygmunda",
  "ha_16_heat_multiplier.html":"Mnożnik Fouriera półgrupy ciepła",
  "ha_18_uncertainty.html":"Równość w nierówności Heisenberga",
  "ha_20_poisson_extension.html":"Przedłużenie Poissona na półpłaszczyznę",
  "ha_23_littlewood_paley.html":"Bloki Littlewooda–Paleya",
  "ha_24_regularities.html":"Skalowanie ważonych norm pakietów",
  "at_01_circle_cone.html":"Stożek nad okręgiem i kontrakcja do wierzchołka",
  "at_04_cover_monodromy.html":"Monodromia skończonego nakrycia okręgu",
  "at_07_local_trivialization.html":"Torus jako wiązka: lokalna trywializacja",
  "at_26_elliptic_degeneration.html":"Rodzina krzywych eliptycznych degenerująca do węzła: przekrój rzeczywisty",
  "at_35_one_point_compactification.html":"Jednopunktowe uzwarcenie płaszczyzny",
  "dg_10_partition_of_unity.html":"Podział jedności na okręgu",
  "dg_10_angle_form_period.html":"Okres formy kąta na płaszczyźnie bez początku",
  "dg_10_annulus_boundary_orientation.html":"Orientacja brzegu pierścienia",
  "dg_13_sphere_exponential.html":"Odwzorowanie wykładnicze na sferze",
  "dg_13_sphere_geodesics.html":"Geodezyjne sfery i antypody",
  "dg_13_flat_torus_cut_locus.html":"Zbiór cięcia płaskiego torusa",
  "dg_13_hyperbolic_models.html":"Geodezyjna w czterech modelach geometrii hiperbolicznej",
  "dg_11_flamm_paraboloid.html":"Paraboloida Flamma: przekrój metryki Schwarzschilda",
  "dg_13_schwarzschild_orbits.html":"Schwarzschild: geodezyjne cząstek masywnych",
  "dg_13_schwarzschild_light.html":"Schwarzschild: geodezyjne światła",
  "dg_11_flrw_expansion.html":"FLRW: rozszerzanie przestrzeni",
  "dg_19_birth_death.html":"Narodziny i zanik pary punktów krytycznych",
  "dg_13_revolution_torus_geodesics.html":"Geodezyjne torusa obrotowego",
  "dg_14_catenoid_helicoid.html":"Lokalna izometria katenoidy i helikoidy",
  "dg_01_torus_tangent.html":"Płaszczyzna styczna i normalna do torusa",
  "dg_11_minkowski_boost.html":"Czasoprzestrzeń Minkowskiego: transformacja Lorentza",
  "dg_14_geodesic_ball_areas.html":"Pola kul geodezyjnych przy trzech znakach krzywizny",
  "dg_19_klein_models.html":"Butelka Kleina: dwie realizacje tego samego sklejenia",
  "dg_18_morse_coordinates.html":"Lemat Morse’a: prostowanie poziomic zakrzywionego siodła",
  "dg_18_morse_sublevels.html":"Podpoziomice w modelach Morse’a",
  "dg_18_reeb_torus.html":"Poziomice torusa i ich obraz w grafie Reeba",
  "dg_18_saddle_flow.html":"Przepływ siodłowy: rozmaitości stabilna i niestabilna",
  "dg_18_morse_circle_complex.html":"Kompleks Morse’a okręgu: znaki trajektorii",
  "dg_17_zero_index.html":"Indeks zera pola na płaszczyźnie",
  "dg_17_sphere_fields.html":"Poincaré–Hopf: pole obrotowe i gradient wysokości na sferze",
  "dg_15_sard_map.html":"Przykład twierdzenia Sarda: punkty i wartości krytyczne",
  "dg_15_transverse_parabola.html":"Transwersalność: parabola i prosta",
  "dg_15_boundary_transversality.html":"Transwersalność przy brzegu",
  "dg_15_morse_perturbation.html":"Perturbacja funkcji i niezdegenerowane punkty krytyczne",
  "dg_16_tubular_circle.html":"Trójwymiarowe otoczenie tubularne okręgu",
  "dg_14_flrw_friedmann.html":"FLRW: rozwiązania równań Friedmanna",
  "dg_14_flrw_conformal_light.html":"FLRW: światło w czasie kosmicznym i konforemnym",
  "dg_14_principal_curvatures.html":"Krzywizny główne i krzywizna normalna",
  "dg_14_surface_curvatures.html":"Krzywizny Gaussa i średnia wybranych powierzchni",
  "dg_14_jacobi_fields.html":"Pola Jacobiego w stałej krzywiźnie",
  "dg_14_cone_cylinder_holonomy.html":"Transport równoległy na stożku i walcu",
  "dg_14_sphere_holonomy.html":"Holonomia i pole czaszy sferycznej",
  "dg_14_geodesic_triangles.html":"Trójkąty geodezyjne: trzy znaki krzywizny",
  "dg_01_mobius_normal.html":"Wstęga Möbiusa: odwrócenie wektora normalnego",
  "dg_01_stereographic.html":"Rzut stereograficzny z bieguna północnego",
  "dg_01_line_bundles.html":"Wiązka trywialna i wiązka Möbiusa",
  "dg_12_parallel_transport.html":"Transport równoległy po równoleżniku sfery",
  "at_04_cw_sphere.html":"Dołączanie komórki: sfera jako iloraz dysku",
  "at_05_barycentric_subdivision.html":"Iterowany podział barycentryczny trójkąta",
  "at_05_prism_operator.html":"Operator pryzmatu: znoszenie wspólnej krawędzi",
  "at_05_local_homology_star.html":"Homologia lokalna gwiazdy",
  "at_06_mapping_cylinder.html":"Cylinder odwzorowania i retrakcja na przestrzeń docelową",
  "at_12_spectral_pages.html":"Ciąg spektralny: strony E₂, E₃, E₄ i E∞",
  "at_14_whitehead_half.html":"Iloczyn Whiteheada: iloraz jednej części brzegu D² × D²",
  'ha_dirichlet.html':'Jądro Dirichleta',
  'ha_gibbs.html':'Zjawisko Gibbsa',
  'ha_fourier_fejer.html':'Sumy Fouriera–Fejéra',
  'dt_15_radial_disk_static.html':'Transformata Fouriera dysku',
  'dt_16_paley_wiener_static.html':'Zwarty nośnik i wzrost transformaty',
  'dt_wavefront.html':'Zbiory falowe i kryterium Hörmandera',
  'at_10_nerve.html':'Nerw pokrycia',
  'at_10_hawaiian_earring.html':'Kolczyk hawajski — skończone przybliżenia',
  'at_10_solenoid.html':'Solenoid diadyczny — skończone etapy zagnieżdżenia',
  'af_12_norms.html':'Kule jednostkowe ℓᵖ',
  'af_13_projection.html':'Rzut metryczny na kulę euklidesową',
  'af_26_convexity.html':'Moduł wypukłości',
  'af_26_smoothness.html':'Moduł gładkości',
  'af_06_hahn_banach.html':'Hahn–Banach: rozszerzenia funkcjonału',
  'af_07_polar.html':'Kula i jej zbiór polarny',
  'af_07_separation.html':'Oddzielanie zbiorów wypukłych',
  'af_09_krein_milman.html':'Punkty ekstremalne i otoczka wypukła',
  'aa_25_cube.html':'Obroty sześcianu',
  'aa_25_diagonals.html':'Działanie obrotów na przekątnych sześcianu',
  'aa_26_quaternions.html':'Kwaterniony i obroty',
  'aa_26_cover.html':'Nakrycie SU(2) → SO(3)',
  'aa_06_semidirect.html':'Iloczyn półprosty',
  'aa_07_cayley.html':'Graf Cayleya grupy wolnej',
  'aa_07_decomposition.html':'Rozkład paradoksalny grupy wolnej',
  'aa_02_cosets.html':'Warstwy w grupie Z₁₂',
  'aa_03_dihedral.html':'Działanie grupy dihedralnej',
  'az1_47_domain.html':'Gamma, beta i poligamma',
  'az1_48_domain.html':'Dzeta i funkcje pokrewne',
  'az1_49_domain.html':'Theta i funkcje eliptyczne',
  'az1_50_domain.html':'Funkcje specjalne',
  'am1_19_complex_exp.html':'Zespolona funkcja wykładnicza — obrót i skalowanie',
  'at_21_annulus_field.html':'Pole wektorowe na pierścieniu',
  'at_22_compact_support.html':'Nośnik zwarty',
  'at_22_borel_moore.html':'Łańcuchy lokalnie skończone',
  'at_24_cone_perversity.html':'Stożek i perwersyjność',
  'at_25_vanishing_cycle.html':'Cykl zanikający',
  'at_25_root_monodromy.html':'Monodromia pierwiastków',
  'at_26_legendre_periods.html':'Okresy Legendre’a',
  'at_26_legendre_monodromy.html':'Monodromia Legendre’a',
  'at_27_punctured_disk.html':'Nakłuty dysk',
  'at_27_compact_support.html':'Kohomologia z nośnikami zwartymi',
  'at_28_blowup_directions.html':'Kierunki rozdmuchania',
  'at_28_blowup_intersection.html':'Przecięcia po rozdmuchaniu',
  'at_29_inverse_limit.html':'Granica odwrotna',
  'at_29_suspension.html':'Zawieszenie',
  'at_30_tubular_neighborhood.html':'Otoczenie tubularne',
  'at_30_transversality.html':'Transwersalność',
  "rp4_09_normal_test_power.html":"Moc jednostronnego testu normalnego",
  "rp4_11_binomial_coverage.html":"Pokrycie przedziałów: Wald, Wilson, Clopper–Pearson",
  "rp4_12_multiple_testing.html":"Bonferroni, Holm i Benjamini–Hochberg",
  "rp4_13_regression_influence.html":"Wpływ pojedynczej obserwacji na regresję",
  "rp4_15_polynomial_validation.html":"Dobór stopnia wielomianu: trening i walidacja",
  "rp4_18_beta_binomial.html":"Aktualizacja beta–dwumianowa i prognoza",
  "rp4_24_metropolis_step.html":"Skala kroku Metropolisa i autokorelacja",
  "rp4_21_partial_pooling.html":"Częściowe łączenie informacji między grupami",
  "rp4_27_normal_qq.html":"Q–Q: połączone pomiary i błędy",
  "dg_02_flow_commutator.html":"Komutator przepływów: kolejność i prawo kwadratowe",
  "rp4_25_bootstrap_zero.html":"Bootstrap odsetka wad: przypadek na brzegu",
  "rp4_26_kde_bandwidth.html":"Estymacja jądrowa: wybór szerokości pasma",
  "rp4_31_ab_peeking.html":"Test A/B: fałszywe alarmy przy podglądaniu",
  "ts_03_gramian_ellipse.html":"Elipsa osiągalności przy budżecie energii 1",
  'rp1_06_bernoulli.html':'Rozkład Bernoulliego',
  'rp1_06_binomial.html':'Rozkład dwumianowy',
  'rp1_06_geometric.html':'Rozkład geometryczny',
  'rp1_06_negative_binomial.html':'Rozkład ujemny dwumianowy',
  'rp1_06_hypergeometric.html':'Rozkład hipergeometryczny',
  'rp1_06_poisson.html':'Rozkład Poissona',
  'rp1_06_uniform.html':'Rozkład jednostajny',
  'rp1_06_exponential.html':'Rozkład wykładniczy',
  'rp1_06_normal.html':'Rozkład normalny',
  'rp1_06_gamma.html':'Rozkład gamma',
  'rp1_06_chi_square.html':'Rozkład chi-kwadrat',
  'rp1_06_beta.html':'Rozkład beta',
  'rp1_06_student.html':'Rozkład t-Studenta',
  'rp1_06_cauchy.html':'Rozkład Cauchy’ego',
  'rp1_06_lognormal.html':'Rozkład logarytmiczno-normalny',
  'rp1_06_fisher.html':'Rozkład Fishera–Snedecora',
  'rp1_06_weibull.html':'Rozkład Weibulla',
  'rp1_06_laplace.html':'Rozkład Laplace’a',
  'rp1_06_pareto.html':'Rozkład Pareta',
  'rp1_07_convergence.html':'Rodzaje zbieżności',
  'rp1_08_lln.html':'Prawo wielkich liczb',
  'rp1_09_clt.html':'Centralne twierdzenie graniczne',
  'rp1_10_conditional_projection.html':'Warunkowa wartość oczekiwana jako rzut',
  'rp1_12_markov.html':'Dwustanowy łańcuch Markowa',
  'rp1_13_stopping_time.html':'Czas zatrzymania błądzenia losowego',
  'rp1_14_martingale_transform.html':'Transformacja martyngałowa',
  "rp3_02_ito_left_sums.html":"Lewostronne sumy Itô dla funkcji Wₜ²",
  "rp3_03_ito_quadratic_variation.html":"Wariacja kwadratowa procesu Itô",
  'rp3_08_girsanov.html':'Zmiana rozkładu przy zmianie miary — twierdzenie Girsanowa',
  'rp3_09_cameron_martin.html':'Przesunięcia Camerona–Martina i energia dyadyczna',
  'rp3_10_levy.html':'Trajektorie procesów Lévy’ego',
  'rp3_11_poisson_measure.html':'Losowa miara skoków i kompensacja',
  'rp3_12_jump_ito.html':'Poprawka skokowa we wzorze Itô',
  'rp3_13_jump_ou.html':'Skokowy proces Ornsteina–Uhlenbecka',
  'rp3_15_wiener_functionals.html':'Funkcjonały trajektorii Wienera',
  'rp3_16_wick_rotation.html':'Obrót Wicka dla modu własnego',
  'rp3_07_feynman_kac.html':'Formuła Feynmana–Kaca dla równania ciepła',
  'rp3_euler_maruyama.html':'Euler–Maruyama i Milstein',
  'rp3_05_geometric_brownian.html':'Geometryczny ruch Browna',
  'rp3_ito_stratonovich.html':'Całki Itô i Stratonovicha',
  'rp2_04_poisson.html':'Proces Poissona',
  'rp2_05_markov.html':'Łańcuch Markowa w czasie ciągłym',
  'rp2_06_gaussian.html':'Procesy gaussowskie i ich kowariancje',
  'rp2_07_wiener.html':'Skalowanie procesu Wienera',
  "rp2_07_wiener_reflection.html":"Zasada odbicia ruchu Browna",
  'rp2_08_brownian.html':'Wielowymiarowy ruch Browna',
  'rp2_10_branching.html':'Proces Galtona–Watsona',
  "rp2_12_brownian_exit.html":"Zatrzymanie ruchu Browna na dwóch barierach",
  'rp2_13_covariation.html':'Wariacja kwadratowa i kowariacja',
  'rp2_14_compensation.html':'Kompensacja procesu Poissona'
});
function atlasPlotModuleId(moduleId){
  if(typeof moduleId!=='string')return '';
  // Normalize only the historical Reader plot keys, not chapter identities.
  return moduleId.replace(/^TOP-/, 'AT-').replace(/^AG-(0[1-5])$/, 'ALG-$1')
    .replace(/^AF-(06|07|09|12|13|26)$/, 'FA-$1');
}
const ATLAS_LOCAL_PLOT_ANCHORS=Object.freeze({
  "AGRF-02":{"gw_37_bfs_dfs_archive.html":"def:tg-algo-bfs","gw_topological.html":"sec:tg-algo-dag","gw_37_tarjan_low.html":"thm:tg-dfs-bridge"},
  "AGRF-03":{"gw_bst.html":"sec:tg-bst"},
  "AGRF-04":{"gw_02_red_black.html":"sec:gw-rb-insertion"},
  "AGRF-05":{"gw_44_avl_rotations.html":"sec:gw-avl-repair"},
  "AGRF-07":{"gw_dijkstra.html":"sec:tg-weighted-dijkstra","gw_38_bellman_ford.html":"thm:tg-weighted-bellman","gw_38_floyd_warshall.html":"sec:tg-weighted-floyd"},
  "AGRF-08":{"gw_astar.html":"sec:tg-weighted-astar"},
  "AGRF-09":{"gw_39_prim.html":"thm:tg-mst-prim","gw_39_kruskal_archive.html":"thm:tg-mst-kruskal"},
  "AGRF-10":{"gw_46_blossom_contraction.html":"sec:gw-blossom-contraction"},
  "AGRF-11":{"gw_maxflow.html":"sec:tg-flow-ff","gw_40_edmonds_karp.html":"sec:tg-flow-ek","gw_40_dinic.html":"sec:tg-flow-dinic"},
  "DGR-05":{"gw_16_skeleton_homology.html":"sec:tg-cellular-hodge"},
  "DGR-08":{"dg_18_reeb_torus.html":"sec:tg-reeb-genus"},
  "DGR-09":{"gw_15_morse_collapse.html":"sec:tg-forman-collapse"},
  "GRF-01":{"gw_01_havel.html":"sec:tg-havel","gw_01_graph_products.html":"sec:gw-graph-products"},
  "GRF-02":{"gw_02_prufer.html":"sec:tg-prufer","gw_02_fundamental_cycles_archive.html":{"environmentLine":"\\begin{definicja}[Cykl fundamentalny]"},"gw_02_trees_forests.html":"sec:tg-def-drzewo","gw_02_rooted_tree.html":"sec:tg-ukorzenione","gw_02_bridges.html":"sec:tg-mosty"},
  "GRF-03":{"gw_45_tournament_path.html":"sec:gw-tournament-hamilton"},
  "GRF-04":{"gw_03_euler_hamilton.html":"sec:tg-euler-def","gw_03_hierholzer.html":"ex:tg-hierholzer-multigraf"},
  "GRF-06":{"gw_05_konig.html":"thm:tg-konig","gw_matching.html":"thm:tg-berge","gw_05_hall.html":"thm:tg-hall"},
  "GRF-08":{"gw_05_hamilton.html":"sec:tg-hamilton","gw_05_dirac.html":"thm:tg-dirac"},
  "GRF-12":{"gw_12_tutte.html":"sec:tg-deletion-contraction"},
  "GRF-14":{"gw_10_minor.html":"lem:tg-kuratowski-model-minor"},
  "GRF-19":{"gw_08_cycle_spectrum.html":"sec:tg-spectrum-tree","gw_08_kirchhoff.html":"thm:tg-kirchhoff","gw_08_hodge.html":"thm:tg-hodge-harmonic"},
  "GRF-20":{"gw_43_random_walk.html":"sec:tg-expander-irregular"},
  "GW-22":{"gw_22_hopf_link.html":"sec:kt-intersection"},
  "TGRF-02":{"aa_07_cayley.html":"sec:tg-universal-cover"},
  "TGRF-04":{"gw_09_planar_faces_archive.html":"thm:tg-euler-plane"},
  "TGRF-05":{"gw_coloring.html":"sec:tg-five-color","gw_10_kuratowski.html":"thm:tg-kuratowski"},
  "TGRF-07":{"gw_11_planar_dual.html":"sec:tg-dual"},
  "TGRF-08":{"gw_13_annulus.html":"sec:tg-dual-triangulation","gw_13_genus2.html":"prop:tg-triangulation-dual-embedding"},
  "TGRF-13":{"gw_21_satellite.html":"sec:tg-jsj-knots","gw_21_jsj_graph.html":"sec:tg-jsj-graph-def","gw_21_jsj_loop.html":"ex:tg-jsj-sol-torus-bundle"},
  "TGRF-16":{"d4_e8.html":"thm:tg-E8-unimodular","gw_25_kirby_basis_archive.html":"prop:tg-kirby-congruence","gw_23_plumbing_chain_archive.html":{"environmentLine":"\\begin{definicja}[Łańcuch plumbingowy]"}},
  "TWZ-01":{"gw_18_mirror.html":"sec:kt-podstawy","gw_18_torus_knots_links_archive.html":{"environmentLine":"\\begin{przyklad}[Węzły torusowe]"}},
  "TWZ-02":{"gw_02_reidemeister.html":"sec:kt-diagramy"},
  "TWZ-03":{"gw_18_borromean.html":"sec:kt-linking"},
  "TWZ-04":{"gw_18_fox.html":"sec:kt-fox","gw_18_wirtinger.html":"sec:kt-wirtinger"},
  "TWZ-05":{"gw_18_hopf_surface.html":"sec:kt-seifert","gw_04_seifert.html":"sec:kt-seifert"},
  "TWZ-07":{"gw_18_kauffman.html":"sec:kt-jones"},
  "TWZ-08":{"gw_19_tait_checkerboard.html":"sec:tg-tait-def","gw_19_tait_duality_archive.html":{"environmentLine":"\\begin{stwierdzenie}[Dualność grafów Taita]"}},
  "TWZ-10":{"gw_18_braid_closure.html":"sec:kt-warkocze"},
  "TWZ-13":{"gw_20_tubular_trefoil.html":"sec:kt-peryferia","gw_20_dehn_slope.html":"sec:kt-dehn"},
  "TWZ-14":{"gw_20_figure_eight.html":"sec:kt-hyperbolic"},
  "TWZ-19":{"gw_22_connected_sum.html":"st:kt-concordance-slice"},
  "RRZ-14":{"rrz_14_resonance.html":"rrz:ex:resonant-oscillator"},
  "RRZ-17":{"rrz_17_floquet.html":{"environmentLine":"\\begin{przyklad}[Skalarny układ z częścią okresową]"}},
  "RRZ-18":{"rrz_18_green.html":"rrz:ex:green-dirichlet"},
  "RRZ-19":{"rrz_19_sturm_modes.html":"rrz:ex:sturm-standard-bcs"},
  "RRZ-20":{"rrz_20_bratu.html":{"environmentLine":"\\begin{przyklad}[Dwa rozwiązania z metodą strzelania]"}},
  "RRZ-22":{"rrz_22_imaginary_spectrum.html":{"environmentLine":"\\begin{przyklad}[Czysto urojone widmo i trzy portrety]"}},
  "RRZ-23":{"rrz_23_damped_pendulum.html":"rrz:thm:damped-pendulum"},
  "RRZ-25":{"rrz_25_center_manifold.html":{"environmentLine":"\\begin{przyklad}[Dokładna rozmaitość centralna]"}},
  "RRZ-29":{"rrz_29_pendulum_separatrix.html":{"environmentLine":"\\begin{przyklad}[Wahadło zachowawcze i separatrysa]"}},
  "RRZ-31":{"rrz_31_adaptive_step.html":{"environmentLine":"\\begin{przyklad}[Odrzucenie i ponowne wykonanie kroku]"}},
  "RRZ-32":{"rrz_32_multistep_modes.html":{"environmentLine":"\\begin{przyklad}[Tłumienie dodatkowego modu]"}},
  "RU-01":{"ru_01_rl_kernel.html":"rtpc:def:fractional-left"},
  "RU-02":{"ru_02_rl_caputo.html":"rtpc:ex:rl-caputo-affine"},
  "RU-03":{"ru_03_gl_weights.html":"rtpc:lem:gl-weights"},
  "RU-04":{"ru_04_fractional_laplacian.html":"rtpc:ex:fractional-laplacian-gaussian"},
  "RU-05":{"ru_05_fractional_oscillator.html":"rtpc:thm:mittag-linear-caputo"},
  "RU-07":{"ru_07_mittag_leffler.html":"rtpc:thm:mittag-asymptotic"},
  "RU-11":{"ru_11_subdiffusion.html":"rtpc:thm:time-subordination"},
  "RU-12":{"ru_12_gl_convergence.html":"rtpc:thm:CQ-convergence"},
  "RRZ-02":{"rrz_02_logistic.html":"rrz:ex:logistic"},
  "RRZ-28":{"rrz_28_hopf.html":"rrz:thm:hopf"},
  "RRZ-33":{"rrz_33_stiff.html":{"environmentLine":"\\begin{przyklad}[Oscylacje w sztywnym równaniu]"},"rrz_33_oscillator.html":{"environmentLine":"\\begin{przyklad}[Oscylator harmoniczny]"}},
  "RRZ-34":{"rrz_34_bvp.html":"rrz:thm:fd-error"},
  "GLR-06":{"aa_26_cover.html":"glr:ex:nakrycie-su2","at_circle_cover_helix.html":"glr:ex:nakrycie-okregu"},
  "GLR-09":{"lie_01_weyl_reflections_archive.html":"glr:ex:weyl-u"},
  "TR-17":{"lie_sl2_weights.html":"tr:prz:weyl-su2"},
  "TR-18":{"lie_10_sl3_symmetric_weights_archive.html":{"environmentLine":"\\begin{przyklad}[Potęgi symetryczne i wyznacznik]"}},
  "GMK-28":{"gmk_28_elliptic_ceva_menelaus.html":"gmk:fig:el-ceva-menelaos"},
  "GMK-56":{"gmk_56_spherical_isometries.html":"gmk:fig:klein-sfera-typy"},
  "GMK-58":{"gmk_58_elliptic_isometries.html":"gmk:fig:el-klas-typy"},
  "GMK-57":{"gmk_57_hyperbolic_isometries.html":"gmk:fig:hip-klas-trzy-typy"},
  "GMK-60":{"at_07_hopf.html":"gmk:prop:klein-hopf"},
  "GMK-39":{"gmk_39_farey_models.html":"gmk:fig:hip-poly-farey","gmk_39_regular_tilings.html":"gmk:fig:hip-poly-tiling","gmk_39_saccheri.html":"gmk:fig:hip-poly-saccheri"},
  "GMK-18":{"gmk_18_spherical_ceva_menelaus.html":"gmk:fig:sfera-ceva-menelaos","gmk_18_spherical_euler.html":"gmk:fig:sfera-ceva-euler-counter"},
  "GMK-37":{"gmk_35_hyperbolic_triangle_centers.html":"gmk:fig:hip-centers-altitudes","gmk_37_hyperbolic_ceva_menelaus.html":"gmk:fig:hip-centers-menelaus"},
  "GMK-25":{"gmk_23_elliptic_triangle_centers.html":"gmk:fig:el-srodkowe-znak"},
  "GMK-03":{"gmk_03_euclidean_triangle_centers.html":"gmk:fig:cztery-obiekty"},
  "GMK-42":{"gmk_42_affine_shear.html":"gmk:fig:afiniczna-shear"},
  "GMK-32":{"gmk_32_hyperbolic_parallel.html":"gmk:fig:hip-rownoleglosc"},
  "GMK-41":{"gmk_41_mobius.html":"gmk:fig:inv-postacie-normalne","gmk_41_inversion_point.html":"gmk:fig:inv-konstrukcja"},
  "GMK-08":{"gmk_08_euler_ninepoints.html":"gmk:fig:dziewiec-punktow","gmk_08_ceva_concurrence.html":"gmk:fig:ceva"},
  "GMK-34":{"gmk_34_hyperboloid_geodesic.html":"gmk:fig:hip-lorentz-geodesic","gmk_34_hyperboloid_projections.html":"gmk:fig:hip-lorentz-projections"},
  "GMK-19":{"gmk_19_sphere_regular_tiles.html":"gmk:fig:sfera-wielokaty-podzial"},
  "GMK-16":{"gmk_16_spherical_polar.html":"gmk:fig:sfera-trig-polar"},
  "GMK-15":{"gmk_15_spherical_incircle.html":"gmk:fig:sfera-centra-incircle","gmk_15_spherical_circumcircle.html":"gmk:fig:sfera-centra-circum"},
  "GMK-13":{"gmk_13_spherical_triangle.html":"gmk:fig:trojkat-sferyczny","gmk_13_spherical_triangle_centers.html":"gmk:fig:sfera-srodkowa-dwusieczna-symediana"},
  "GMK-11":{"gmk_11_sphere_arc_chord.html":"gmk:fig:sfera-cieciwa-luk"},
  "GMK-48":{"gmk_48_pappus.html":"gmk:fig:rzutowa-pappus","gmk_48_desargues_space.html":"gmk:fig:rzutowa-desargues-przestrzenny"},
  "GMK-45":{"gmk_45_simplex_barycenter.html":"gmk:fig:afin-figury-simplex"},
  "GMK-21":{"gmk_21_antipodal_quotient.html":"gmk:fig:klein-eliptyczna-iloraz"},
  "GMK-31":{"dg_13_hyperbolic_models.html":"gmk:fig:hip-modele"},
  "GMK-33":{"gmk_33_horocycle_limit.html":"gmk:fig:hip-granica"},
  "GMK-40":{"dg_14_geodesic_triangles.html":"gmk:fig:porownanie-right"},
  "GMK-44":{"gmk_44_cone_sections.html":"gmk:fig:afin-quadric-cone-sections","gmk_44_quadrics_central.html":"gmk:fig:afin-quadric-quadrics-central","gmk_44_quadrics_parabolic.html":"gmk:fig:afin-quadric-quadrics-parabolic","gmk_44_quadrics_cylinders.html":"gmk:fig:afin-quadric-quadrics-cylinders"},
  "GMK-51":{"gmk_51_conic_charts.html":"gmk:fig:rzutowa-trzy-mapy-stozkowej","gmk_51_quadric_rulings.html":"gmk:fig:rzutowa-kwadryka-rodziny","gmk_51_pascal_dynamic.html":"gmk:fig:rzutowa-pascal"},
  "GMK-55":{"al_27_two_reflections.html":"gmk:fig:klein-dwa-odbicia"},

  "P4-09":{"rp4_09_normal_test_power.html":"thm:normal-power"},
  "P4-11":{"rp4_11_binomial_coverage.html":"thm:clopper-pearson"},
  "P4-25":{"rp4_25_bootstrap_zero.html":"ex:bootstrap-zero"},
  "P4-21":{"rp4_21_partial_pooling.html":{"environmentLine":"\\begin{przyklad}[Dwie grupy o różnej liczebności]"}},
  "P4-26":{"rp4_26_kde_bandwidth.html":"thm:kde-bias-var"},
  "P4-27":{"rp4_27_normal_qq.html":{"environmentLine":"\\begin{przyklad}[Trzy grupy, normalne błędy, nienormalna mieszanina]"}},
  "P4-24":{"rp4_24_metropolis_step.html":{"environmentLine":"\\begin{przyklad}[Dwie propozycje i ich konsekwencje]"}},
  "P4-18":{"rp4_18_beta_binomial.html":{"environmentLine":"\\begin{przyklad}[Kontrola jakości: 7 wad na 100 sztuk]"}},
  "P4-12":{"rp4_12_multiple_testing.html":{"environmentLine":"\\begin{przyklad}[Te same cztery testy, inny cel]"}},
  "P4-13":{"rp4_13_regression_influence.html":{"environmentLine":"\\begin{stwierdzenie}[Dlaczego obserwacje skrajne mogą mieć małe reszty?]"}},
  "P4-15":{"rp4_15_polynomial_validation.html":{"paragraphLine":"\\paragraph{Interpretacja.}"}},
  "P4-31":{"rp4_31_ab_peeking.html":{"environmentLine":"\\begin{uwaga}[Podglądanie danych i niedotrzymanie planu]"}},
  "TS-03":{"ts_03_gramian_ellipse.html":"prz:lin25-gramian"},
  "P2-07":{"rp2_07_wiener_reflection.html":"thm:wiener-reflection"},
  "P2-12":{"rp2_12_brownian_exit.html":{"environmentLine":"\\begin{zadanie}[Ruina z dwiema granicami w czasie ciągłym]"}},
  "P3-02":{"rp3_02_ito_left_sums.html":"lem:step-approx-ito"},
  "P3-03":{"rp3_03_ito_quadratic_variation.html":"lem:ito-qv"},
  "KAT-03":{"kat_iloraz.html":{"environmentLine":"\\begin{przyklad}[Funktory między kategoriami z jednym obiektem]"}},
  "LIE-01":{"lie_01_rank_two_roots_archive.html":"aa:prz:classical-roots","lie_01_weyl_reflections_archive.html":"aa:tw:weyl-chambers","lie_01_dynkin_archive.html":"aa:tw:finite-dynkin"},
  "LIE-10":{"lie_10_sl3_symmetric_weights_archive.html":"aa:prz:lie-highest-sl3"},
  "OP-09":{"op_09_resolvent_norm_archive.html":"cor:op09-resolvent-distance","op_09_spectral_power_norms_archive.html":"thm:op09-spectral-radius"},
  "OP-12":{"op_12_dunford_contours_static.html":"ex:op12-exponential-rational"},
  "OP-21":{"op_21_nevanlinna_pick_archive.html":"ex:op21-two-points"},
  "AZ1-03":{"az1_03_exp_modulus.html":"az1:cor:exp-geometry","az1_03_trig_modulus.html":"ma2:def:complex-trig","az1_03_log_modulus.html":"ma2:thm:principal-log","az1_03_power_modulus.html":"ma2:def:complex-power","az1_03_inverse_modulus.html":"ma2:thm:standard-inverse-branches","az1_03_arcosh_modulus.html":"ma2:thm:principal-arcosh"},
  "ME-06":{"me_06_quadratic_simple_archive.html":"thm:simple-up"},
  "ME-17":{"me_17_lebesgue_decomposition_archive.html":{"environmentLine":"\\begin{przyklad}[Rozkład dyskretno-ciągły]"}},
  "TG-03":{"tg_03_biquadratic_lattice_archive.html":"aa:prz:biquadratic-galois-lattice"},
  "TG-09":{"tg_09_cyclotomic_eight_archive.html":"aa:prz:cyclotomic-eight"},
  "TG-10":{"tg_10_frobenius_f8_archive.html":"aa:prz:finite-cubics"},
  "TG-11":{"tg_11_pentagon_construction_archive.html":"aa:prz:constructible-pentagon"},
  "TG-12":{"tg_12_cubic_discriminant_archive.html":"aa:tw:cubic-disc"},
  "PDE-24":{"pde_24_burgers_riemann_archive.html":"thm:pde24-riemann"},
  "PDE-25":{"pde_25_blowup_archive.html":"thm:pde25-blowup"},
  "PDE-27":{"pde_27_fisher_wave_archive.html":"ex:pde27-explicit"},
  "PDE-29":{"pde_29_obstacle_archive.html":"thm:pde29-LS"},
  "PDE-30":{"pde_30_homogenization_archive.html":"thm:pde30-1d"},
  "PDE-03":{"pde_03_disk_dirichlet_archive.html":"prop:pde3-fourier-disk"},
  "PDE-04":{"pde_04_heat_modes_archive.html":{"environmentLine":"\\begin{przyklad}[Mody własne na odcinku]"}},
  "PDE-05":{"pde_05_wave_modes_archive.html":{"environmentLine":"\\begin{przyklad}[Brak tłumienia modów]"}},
  "PDE-18":{"pde_18_square_membrane_archive.html":{"environmentLine":"\\begin{przyklad}[Odcinek i prostokąt]"}},
  "AM1-20":{"am1_20_takagi.html":"prz:am1-20-takagi"},
  "ALG-04":{"alg_04_whitney_umbrella.html": "prz:ga4-whitney-normalizacja", "alg_04_elliptic_group_archive.html":{"environmentLine":"\\begin{przyklad}[Skąd bierze się rysunkowa reguła siecznych?]"},"ag_surface_degeneration.html":"rem:ag-flat-xy-degeneration"},
  "ALG-12":{"alg_12_double_fiber_archive.html":{"environmentLine":"\\begin{przyklad}[Pokrycie étale poza rozgałęzieniem]"}},
  "ALG-19":{"alg_19_torsion_archive.html":"ga:thm:abelian-prime-to-char"},
  "ALG-06":{"alg_06_cayley_cubic.html":"prz:ga6-cayley-wezly"},
  "ALG-21":{"alg_21_lattice_points_archive.html":"ga:def:toric-lattice-polytope","alg_21_toric_singularities_archive.html":"ga:ex:toric-singular-cone-hilbert-basis"},
  "ALG-24":{"alg_24_torus_orbits_archive.html":"ga:ex:git-opposite-weights"},
  'ALG-16':{'alg_16_segre_chart_archive.html':'ga:lem:proj-segre-embedding'},
  "AM1-03":{"am1_03_nested_intervals_archive.html":"ma1:thm:nested-intervals"},
  "AM1-08":{"am1_08_tail_bounds_archive.html":"ma1:def:liminf-limsup"},
  "AM1-15":{"am1_15_continuity_archive.html":"ma1:ex:continuous-polynomials","am1_15_square_inverse_archive.html":"ma1:ex:square-inverse-continuous"},
  "AM1-16":{"am1_16_uniform_continuity_archive.html":"ma1:ex:square-not-uniform"},
  "AM1-18":{"am1_18_function_powers_archive.html":"ma1:ex:function-powers"},
  "AM1-21":{"am1_21_secant_archive.html":"ma1:ex:derivative-basic","am1_21_discontinuous_derivative_archive.html":"ma1:ex:discontinuous-derivative"},
  "AM1-22":{"am1_22_mean_value_archive.html":"ma1:thm:lagrange"},
  "AM1-23":{"am1_23_higher_derivatives_archive.html":"ma1:def:higher-derivatives"},
  "AM1-24":{"am1_24_taylor_exp_archive.html":"ma1:ex:taylor-exp"},
  "AM1-25":{"am1_25_cubic_extrema_archive.html":"ma1:thm:first-derivative-test"},
  "AM1-30":{"am1_30_riemann_darboux_archive.html":"ma1:ex:riemann-square"},
  "AM1-34":{"am1_34_integral_applications_archive.html":"ma1:thm:rotation-volume"},
  "AM1-36":{"am1_36_lebesgue_concentration_archive.html":"ma1:ex:lebesgue-concentration"},
  "AM2-38":{"am2_38_oriented_form_archive.html":"ma2:fig:form-oriented-area"},
  "AM2-39":{"am2_39_two_paths_archive.html":"ma2:ex:line-two-paths"},
  "GMT-06":{"gmt_03_cantor_iterations_archive.html":"thm:cantor-dimension-26","gmt_03_koch.html":"prz:gmt-03-koch-sierpinski","gmt_03_sierpinski.html":"prz:gmt-03-koch-sierpinski"},
  'AM1-05':{'am1_05_complex_product_archive.html':'ma1:prop:complex-multiplication-matrix'},
  'AM1-06':{'am1_06_sequence_archive.html':'ma1:ex:inverse-sequence'},
  'AM1-10':{'am1_10_rearrangements_archive.html':'ma1:thm:riemann-rearrangement'},
  'AM1-26':{'am1_26_jensen_archive.html':'ma1:thm:jensen'},
  'ALG-18':{'alg_18_saddle_section_archive.html':'ga:ex:family-projective-conic'},
  'AM1-37':{'am1_37_quadrature_archive.html':'ma1:ex:quadrature-exp'},
  'AM2-12':{
    'am2_12_bernstein_archive.html':'ma2:ex:approx-bernstein-surface',
    'am2_12_runge_archive.html':'ma2:ex:approx-runge-table'
  },
 "RTPC-22":{"rtpc_bochner.html":"def:bochner-simple-integral15b"},
 "RTPC-10":{"rtpc_lebesgue_stieltjes.html":"rtpc:thm:ls-decomp"},
 "RTPC-04":{"rtpc_kh.html":"it:def:kh-gauge"},
 "RTPC-09":{"it_riemann_stieltjes.html":"it:def:rs-integral"},
 "KAT-33":{"kat_nerw.html":"cat:ex:nerve-poset-group"},
 "KAT-10":{"kat_yoneda.html":"cat:thm:yoneda-contra"},
 "KAT-08":{"kat_inverse.html":"przyklad:inverse-limit","kat_direct.html":"tw:colimits-set"},
 "KAT-07":{"kat_pullback.html":"przyklad:włokna","kat_pushout.html":"def:pushout","kat_equalizer.html":"def:equalizer"},
 "KAT-11":{"kat_adjunction.html":"przyklad:exponential-set"},
 "KAT-25":{"kat_lokalizacja.html":"cat:def:categorical-localization"},
  "KAT-26": {"kat_kan.html":"cat:thm:pointwise-lan"},
  "KAT-15": {"kat_15_monada.html":"przyklad:list-monad"},
  "AT-01": {"at_01_circle_cone.html": {"sourceLine": "Dla niepustej przestrzeni $X$ \\emph{stożek niezredukowany}"}},
  "AT-07": {"at_07_local_trivialization.html": {"environmentLine": "\\begin{definicja}[Lokalnie trywialna wiązka]"}},
  "AT-26": {"at_26_elliptic_degeneration.html": "thm:picard-lefschetz-xiv"},
  "AT-35": {"at_35_one_point_compactification.html": "def:at-equiv-representation-sphere"},
  "AT-05": {"at_05_barycentric_subdivision.html": "lem:male-lancuchy", "at_05_prism_operator.html": "eq:prism-identity", "at_05_local_homology_star.html": "prz:homologia-lokalna-r-ramion-at05"},
  "AT-06": {"at_06_mapping_cylinder.html": "fig:cylinder-whiteheada"},
  "DG-01": {"dg_01_torus_tangent.html": {"environmentLine": "\\begin{przyklad}[Torus jako regularna poziomica]"}, "dg_01_mobius_normal.html": "prz:mobius", "dg_01_stereographic.html": "prz:sfera", "dg_01_line_bundles.html": "prop:mobius-nietrywialna"},
  "DG-02": {"dg_02_flow_commutator.html":"fig:komutator-przeplywow"},
  "DG-10": {"dg_10_partition_of_unity.html": "thm:podzial-jednosci-formy", "dg_10_angle_form_period.html": "prz:de-rham-s1", "dg_10_annulus_boundary_orientation.html": "def:orientacja-brzegu"},
  "DG-11": {"dg_11_minkowski_boost.html": "fig:poincare-boost", "dg_11_flrw_expansion.html": "prz:flrw-metryka", "dg_11_flamm_paraboloid.html": "prz:metryka-schwarzschild"},
  "DG-12": {"dg_12_parallel_transport.html": "prz:transport-sfera"},
  "DG-13": {"dg_13_revolution_torus_geodesics.html": "prz:geodezyjne-torus-obrotowy", "dg_13_schwarzschild_light.html": "fig:geodezyjna-schwarzschild-foton", "dg_13_schwarzschild_orbits.html": "prz:geodezyjne-schwarzschild", "dg_13_sphere_exponential.html": "prz:geodezyjne-sfera", "dg_13_sphere_geodesics.html": "fig:geodezyjne-antypody", "dg_13_flat_torus_cut_locus.html": "prz:ciecie-torus", "dg_13_hyperbolic_models.html": "fig:geodezyjne-dysk-hiperboloida"},
  "DG-14": {"dg_14_catenoid_helicoid.html": "prz:katenoida-helikoida", "dg_14_geodesic_ball_areas.html": {"paragraphLine": "Reszty są jednostajne względem $v\\in S_pM$: zależność"}, "dg_14_principal_curvatures.html": "def:druga-forma-podstawowa", "dg_14_surface_curvatures.html": "prz:egregium-cztery", "dg_14_jacobi_fields.html": "prz:jacobi-sfera", "dg_14_cone_cylinder_holonomy.html": "prop:holonomia-plaskosc", "dg_14_sphere_holonomy.html": "prz:holonomia-sfera", "dg_14_geodesic_triangles.html": "fig:gb-trojkaty-modele", "dg_14_flrw_friedmann.html": "fig:flrw-skala", "dg_14_flrw_conformal_light.html": "fig:flrw-konforemny"},
  "DG-15": {"dg_15_sard_map.html": "thm:sard", "dg_15_transverse_parabola.html": "prz:transwersalne-parabola", "dg_15_boundary_transversality.html": "prz:transwersalnosc-brzeg-19", "dg_15_morse_perturbation.html": "def:morse-pochodna"},
  "DG-16": {"dg_16_tubular_circle.html": "fig:tubularna-15"},
  "DG-17": {"dg_17_zero_index.html": {"environmentLine": "\\begin{definicja}[Indeks zera pola]"}, "dg_17_sphere_fields.html": "fig:poincare-hopf-16"},
  "DG-18": {"dg_18_morse_coordinates.html": "prz:morse-zakrzywione-siodlo-22", "dg_18_morse_sublevels.html": "fig:uchwyty-morse-17", "dg_18_reeb_torus.html": "fig:grafy-reeba-22", "dg_18_saddle_flow.html": "def:stable-morse-17", "dg_18_morse_circle_complex.html": "prz:morse-okrag-znaki-22"},
  "DG-19": {"dg_19_klein_models.html": "fig:skrecony-uchwyt-klein-24", "dg_19_birth_death.html": "fig:znoszenie-uchwytow-18"},
  "AT-12": {"at_12_spectral_pages.html": {"environmentLine": "\\begin{twierdzenie}[Kohomologiczny ciąg spektralny]"}},
  "AT-14": {"at_14_whitehead_half.html": {"environmentLine": "\\begin{definicja}[Iloczyn Whiteheada]"}},
  "AT-04": {"at_04_homotopy.html": "def:homotopia-topologiczna", "at_04_covering.html": "prz:exp-nakrycie", "at_torus_retraction.html": "def:retrakt-deformacyjny", "at_annulus_retraction.html": "prz:retrakcja-pierscien", "at_circle_cover_helix.html": "fig:nakrycie-okragu", "at_04_cover_monodromy.html": "prz:nakrycie-m-arkuszy", "at_04_cw_sphere.html": "fig:cw-s2"},
  "ALG-01":{"ag_01_przeciecia.html":"st:V-ideal"},
  "AZ1-47": {"az1_47_gamma.html":"az1:thm:gamma-meromorphic-extension","az1_47_beta.html":"az1:thm:complex-beta-gamma","az1_47_reciprocal_gamma.html":"az1:thm:gamma-reciprocal-product","az1_47_digamma.html":"az1:thm:gamma-reciprocal-product","az1_47_polygamma.html":"az1:thm:gamma-reciprocal-product"},
  "AZ1-48": {"az1_48_zeta.html":"az1:thm:zeta-meromorphic-continuation","az1_48_hurwitz.html":"az1:thm:zeta-meromorphic-continuation","az1_48_eta.html":"az1:thm:zeta-meromorphic-continuation","az1_48_xi.html":"az1:thm:zeta-completed-continuation"},
  "AZ1-49": {"az1_49_theta1.html":"az1:def:elliptic-theta","az1_49_theta2.html":"az1:def:elliptic-theta","az1_49_theta3.html":"az1:def:elliptic-theta","az1_49_theta4.html":"az1:def:elliptic-theta","az1_49_wp.html":"az1:thm:elliptic-wp","az1_49_sn.html":"az1:thm:elliptic-jacobi","az1_49_cn.html":"az1:thm:elliptic-jacobi","az1_49_dn.html":"az1:thm:elliptic-jacobi"},
  "AZ1-50": {"az1_50_lambert0.html":"az1:thm:complex-lambert-main","az1_50_lambertm1.html":"az1:thm:complex-lambert-main","az1_50_airy_ai.html":"az1:thm:complex-airy","az1_50_airy_bi.html":"az1:thm:complex-airy","az1_50_bessel.html":"az1:def:complex-bessel","az1_50_polylog.html":"az1:def:complex-polylog","az1_50_gauss.html":"az1:def:complex-hypergeometric","az1_50_kummer.html":"az1:def:complex-hypergeometric"},
"ALG-02":{"ag_02_domkniecie.html":"tw:projective-closure","ag_03_bezout.html":"tw:bezout-general"},
"ALG-03":{"ag_01_stozek_styczny.html":"pr:ag3-tangent-cones","ag_02_normalizacja.html":"pr:node-normalization"},
"ALG-05":{"ag_01_rozdmuchanie.html":"tw:ga5-plane-charts","ag_02_wezel.html":"prz:ga5-node","ag_03_ostrze.html":"prz:ga5-cusp","ag_03_powierzchnia_osobliwa.html":"prz:ga5-cone","alg_05_exceptional_curve_chain.html":"prz:ga5-cone"},
  "AA-02": {
    "aa_02_cosets.html": "aa:prz:z12-subgroups"
  },
  "AA-03": {
    "aa_03_dihedral.html": "aa:prz:burnside-kwadrat"
  },
  "AA-06": {
    "aa_06_semidirect.html": "aa:def:semidirect"
  },
  "AA-07": {
    "aa_07_cayley.html": "aa:def:free-word",
    "aa_07_decomposition.html": "tw:cztery-kawalki"
  },
  "AA-25": {
    "aa_25_cube.html": "aa:prz:pgl2-tetra-cube",
    "aa_25_diagonals.html": "aa:prz:pgl2-tetra-cube"
  },
  "AA-26": {
    "aa_26_quaternions.html": "aa:st:binary-quaternions",
    "aa_26_cover.html": "aa:tw:binary-unitary"
  },
  "FA-06": {
    "af_06_hahn_banach.html": "thm:hb-normed"
  },
  "FA-07": {
    "af_07_polar.html": "ex:polar-balls",
    "af_07_separation.html": "thm:strong-separation"
  },
  "FA-09": {
    "af_09_krein_milman.html": "thm:krein-milman"
  },
  "FA-12": {
    "af_12_norms.html": "def:sequence-spaces12"
  },
  "FA-13": {
    "af_13_projection.html": "thm:projection-convex13"
  },
  "LIE-05": {"lie_sl2_weights.html": "aa:tw:sl2-simple-modules"},
  "LA-13": {"alg_13_projection.html":"fig:lin13-rzut-geometryczny","alg_13_gram_schmidt.html":"fig:lin13-gram-schmidt"},
  "LA-14": {"alg_14_eigenvectors.html":"def:lin14-wlasne"},
  "LA-15": {"alg_15_qr.html":"prz:lin15-qr","alg_15_svd.html":"fig:lin15-svd-geometria"},
  "LA-20": {"alg_17_jordan.html":"def:lin17-jordan-chain"},
  "LA-25": {"alg_22_grassmann.html":"fig:lin29-grass-normalne"},
  "LA-02": {"al_02_quotient.html": "prz:lin2-warstwy-r2"},
  "LA-03": {"al_03_kernel_image.html": "thm:lin3-rzad-nullity"},
  "LA-04": {"al_04_change_basis.html": "thm:lin4-zmiana-wspolrzednych"},
  "LA-06": {"al_06_determinant.html": "fig:lin6-rownoleglobok"},
  "LA-21": {"al_21_matrix_exp.html": "thm:lin18-exponential"},
  "LA-27": {"al_27_two_reflections.html": "def:lin31-spin-grupa", "al_27_spin2_cover.html": "prz:lin31-spin2"},
  "LA-09": {"al_09_quadratic_forms.html":"prz:lin9-elipsa-metryka"},
  "LA-17": {"al_17_gershgorin.html":"ex:lin-spectral-gershgorin"},
  "ANI2-02": {"ani2_haar_partition.html":"ani2:thm:normalized-additive-haar"},
  "ANI2-17": {"ani2_haar_wavelets.html":"ani2:ex:kozyrev-binary-ternary"},
  "ANI2-13": {"ani2_fourier_ball.html":"ani2:prop:fourier-arbitrary-balls"},
  "ANI3-08": {"ani3_spherical_completeness.html":"ani3:def:spherical-complete"},
  "ANI3-14": {"ani3_orthogonality.html":"ani3:prop:orthogonal-coordinates"},
  "ANI4-26": {"ani4_berkovich_types.html":"ani4:thm:berkovich-line-type-classification"},
  "ANI4-43": {"ani4_annulus_retraction.html":"ani4:thm:curve-skeleton-retraction-continuity"},
  "ANI4-45": {"ani4_tate_skeleton.html":"ani4:thm:tate-curve-circle-skeleton"},
  "ANI4-47": {"ani4_tropical_newton.html":"ani4:thm:tropical-hypersurface-polyhedra"},
  "ANI4-44": {"ani4_metric_graph_laplacian.html":"ani4:def:skeleton-graph-laplacian"},
  "ANI1-02": {"ani1_contraction.html":"ani1:thm:ultrametric-contraction","ani1_locally_constant.html":"ani1:cor:locally-constant-approx"},
  "ANI1-03": {"ani1_pointwise_vs_uniform.html":"ani1:ex:pointwise-discontinuous"},
  "ANI1-05": {"ani1_c0_truncation.html":"ani1:ex:c0-noncompact-support"},
  "ANI1-07": {"ani1_derivative_counterexamples.html":"ani1:ex:strict-zero-derivative-injective"},
  "ANI1-10": {"ani1_anisotropic_ball.html":"ani1:ex:anisotropic-inverse"},
  "ANI1-12": {"ani1_amice_coefficients.html":"ani1:ex:amice-even-indicator"},
  "ANI1-13": {"ani1_power_radius.html":"ani1:thm:power-radius"},
  "ANI1-14": {"ani1_entire_newton.html":"ani1:ex:power-newton-entire"},
  "ANI1-27": {"ani1_lc_convergence.html":"ani1:ex:lc-two-convergences"},
  "TCN-05": {"tcn_padic_tree.html":"tcn:thm:zp-inverse-limit","tcn_ultrametric_balls.html":"tcn:cor:zp-topological"},
  "TCN-15": {"tcn_newton_polygon.html":"tcn:thm:newton-root-values"},
  "TCN-31": {"tcn_hahn_levi_civita.html":"tcn:def:levi-civita"},
  "HA-02": {"ha_dirichlet.html":"prop:dt-series-dirichlet","ha_gibbs.html":"ex:dt-fourier-jump-values"},
  "HA-03": {"ha_fourier_fejer.html": "thm:dt-series-fejer", "ha_03_kernels.html": "thm:dt-periodic-poisson", "ha_03_three_methods.html": "cor:dt-poisson-abel"},
  "HA-06": {"dt_dirac_comb.html": "cor:dt-dirac-comb-fourier", "ha_06_rectangular_fourier.html": "ex:dt-series-torus-product"},
  "HA-07": {"ha_07_dft.html": "ex:ha-dft-harmonic"},
  "HA-09": {"ha_09_maximal.html": "ex:dt-HL-interval"},
  "HA-12": {"ha_12_hilbert.html": "ex:dt-hilbert-interval"},
  "HA-14": {"ha_14_calderon_zygmund.html": "lem:dt-cz-cz-decomp"},
  "HA-16": {"ha_16_heat_multiplier.html": "ex:ha-heat-gaussian"},
  "HA-18": {"ha_18_uncertainty.html": "thm:dt-uncertainty"},
  "HA-20": {"ha_20_poisson_extension.html": "def:dt-hardy-poisson"},
  "HA-23": {"ha_23_littlewood_paley.html": "def:ha-lp-blocks"},
  "HA-24": {"ha_24_regularities.html": "def:ha-besov"},
  "DT-03": {"dt_03_delta.html": "thm:mollifier-delta19", "dt_03_oscillations.html": "ex:oscillations19", "dt_03_cauchy_pv.html": "ex:principal-value19"},
  "DT-05": {"dt_heaviside.html": "ex:heaviside20"},
  "DT-07": {"dt_convolution.html":"ex:dt-convolution-interval","dt_regularization.html":"ex:dt-mollification-Lp-jump"},
  "DT-08": {"dt_surface_jump.html":"ex:dt-ball-boundary"},
  "DT-10": {"dt_modulation.html":{"environmentLine":"\\begin{przyklad}[Fale płaskie]"}},
  "DT-15": {"dt_15_radial_disk_static.html":"ex:dt-fourier-ball"},
  "DT-16": {"dt_16_paley_wiener_static.html":"ex:dt-pws-examples"},
  "DT-23": {"dt_wavefront.html": "ex:dt-wf-transverse-product"},
  "AT-10": {"at_10_nerve.html": "ex:cech-nerve-circle10", "at_10_hawaiian_earring.html": "def:cech-hawaiian-earring10", "at_10_solenoid.html": "def:cech-solenoid10"},
  "FA-14": {
    "af_26_convexity.html": "ex:modulus-hilbert26",
    "af_26_smoothness.html": "ex:smoothness-hilbert26"
  }
});
function appendAtlasChapterPlots(container,source,moduleId){
  const owner=atlasPlotModuleId(moduleId);
  if(Object.hasOwn(ATLAS_LOCAL_PLOT_ANCHORS,owner)){
    const lines=source.replace(/\r\n/g,'\n').split('\n');
    const blocks=[...container.querySelectorAll('.preview-block[data-source-line]')];
    const present=new Map();
    for(const el of container.querySelectorAll('.atlas-plot-host')){
      const id=el.dataset.plotId;
      if(!present.has(id))present.set(id,[]);
      present.get(id).push(el);
    }
    const tails=new Map();
    for(const [id,label] of Object.entries(ATLAS_LOCAL_PLOT_ANCHORS[owner])){
      const existing=present.get(id)||[];
      if(existing.length>1||(existing.length===1&&existing[0].dataset.plotOrigin!=='listing'))continue;
      // An exact source line can anchor an archived figure without editing TeX.
      const bySourceLine=typeof label==='object';
      const paragraphLine=bySourceLine&&label.paragraphLine;
      const token=bySourceLine?(label.environmentLine||label.sourceLine||paragraphLine):'\\label{'+label+'}';
      if(!token)continue;
      const hits=lines.map((line,i)=>{
        const code=line.split('%')[0];
        return (bySourceLine?code.trim()===token:code.includes(token))?i+1:0;
      }).filter(Boolean);
      if(hits.length!==1)continue;
      const line=hits[0];
      let start=line;
      while(!paragraphLine&&start>0&&!/\\begin\{(?:definicja|twierdzenie|stwierdzenie|lemat|przyklad|zadanie|wniosek|uwaga|figure)\}/.test(lines[start-1]))start--;
      const headingLabel=typeof label==='string'&&/^(?:sec|subsec|ch):/.test(label);
      if(headingLabel){
        start=line;
        while(start>0&&!/^\s*\\(?:chapter|section|subsection|subsubsection|paragraph)\*?(?:\s*\[|\s*\{)/.test(lines[start-1]))start--;
      }
      if(!start)continue;
      const pool=headingLabel?[...container.querySelectorAll('h2[data-source-line],h3[data-source-line],h4[data-source-line]')]:paragraphLine?[...container.querySelectorAll('p[data-source-line]')]:blocks;
      const candidates=pool.filter(el=>Number(el.dataset.sourceLine)===start);
      if(candidates.length!==1)continue;
      const anchor=candidates[0], host=document.createElement('div');
      // Move a listing's existing card to the explicit local anchor. Keep the
      // listing in place and keep its card there if the anchor is not usable.
      if(existing.length)host.append(existing[0]);
      else addAtlasPlotHost(host,id,moduleId,'atlas');
      if(!host.firstChild)continue;
      (tails.get(anchor)||anchor).after(host);
      tails.set(anchor,host);
    }
  }
  if(!Object.hasOwn(ATLAS_CHAPTER_PLOT_ANCHORS,owner))return;
  const heading=source.replace(/^\s*%[^\r\n]*(?:\r?\n|$)/gm,'').match(/^\s*(?:\\setcounter\{section\}\{\d+\}\s*)?\\(?:chapter|section)\{[^\r\n]*\}\s*\\label\{([^{}\r\n]+)\}/);
  if(!heading||heading[1]!==ATLAS_CHAPTER_PLOT_ANCHORS[owner])return;
  const registered=ATLAS_AM2_PLOTS[owner];
  const ids=Array.isArray(registered)?registered:[registered];
  const present=new Set([...container.querySelectorAll('.atlas-plot-host')].map(el=>el.dataset.plotId));
  // Only chapter-level plots may fall back to the chapter-end section.
  const missing=ids.filter(id=>!present.has(id)&&!Object.hasOwn(ATLAS_LOCAL_PLOT_ANCHORS[owner]||{},id));
  if(!missing.length)return;
  const section=document.createElement('section'),title=document.createElement('h2');
  title.textContent='Interaktywne ilustracje Atlasu';
  section.setAttribute('aria-label',title.textContent);
  section.append(title);
  for(const id of missing)addAtlasPlotHost(section,id,moduleId,'atlas');
  container.append(section);
}
function addAtlasPlot(parent,source,moduleId){
  // Backend document IDs differ from the printed chapter abbreviations.
  const plotModuleId=atlasPlotModuleId(moduleId);
  if(!Object.hasOwn(ATLAS_AM2_PLOTS,plotModuleId))return;
  const registered=ATLAS_AM2_PLOTS[plotModuleId];
  const ids=Array.isArray(registered)?registered:[registered];
  const matches=[...source.matchAll(/^\s*fig\.write_html\("([a-z0-9_]+\.html)",\s*include_plotlyjs=True(?:,\s*post_script=script)?\s*\)\s*$/gm)];
  matches.push(...source.matchAll(/^\s*fig\.write_html\("([a-z0-9_]+\.html)"\)\s*$/gm));
  // Recognize this literal export form without executing the Python factory.
  matches.push(...source.matchAll(/^\s*figure\(\)\.write_html\("([a-z0-9_]+\.html)"\)\s*$/gm));
  // Match the existing notebook-style listings to their registered browser figures.
  const notebookId=plotModuleId==='AT-22' && /ax\.quiver\(r\*c,r\*s/.test(source) ? 'at_21_annulus_field.html'
    : plotModuleId==='AT-23' && /cumulative_trapezoid\(f,x/.test(source) ? 'at_22_compact_support.html'
    : plotModuleId==='AT-23' && /edges\s*=\s*Counter\(\)/.test(source) ? 'at_22_borel_moore.html'
    : plotModuleId==='AT-25' && /def\s+project\(u,v,r\)/.test(source) && /IntSlider\(min=0,max=1/.test(source) ? 'at_24_cone_perversity.html'
    : plotModuleId==='AT-27' && /def tau\(x\)/.test(source) ? 'at_26_legendre_periods.html'
    : plotModuleId==='AT-27' && /def monodromy\(n\)/.test(source) ? 'at_26_legendre_monodromy.html'
    : plotModuleId==='AT-28' && /def stalk_dimensions\(/.test(source) ? 'at_27_punctured_disk.html'
    : plotModuleId==='AT-28' && /def compact_arc\(/.test(source) ? 'at_27_compact_support.html'
    : plotModuleId==='AT-29' && /def direction\(/.test(source) ? 'at_28_blowup_directions.html'
    : plotModuleId==='AT-29' && /def intersection_form\(/.test(source) ? 'at_28_blowup_intersection.html'
    : plotModuleId==='AT-30' && /def residue_edges\(/.test(source) ? 'at_29_inverse_limit.html'
    : plotModuleId==='AT-30' && /def suspension\(/.test(source) ? 'at_29_suspension.html'
    : plotModuleId==='AT-31' && /def tubular\(/.test(source) ? 'at_30_tubular_neighborhood.html'
    : plotModuleId==='AT-31' && /def intersections\(/.test(source) ? 'at_30_transversality.html'
    : plotModuleId==='P1-10' && /def conditional_projection\(/.test(source) ? 'rp1_10_conditional_projection.html'
    : plotModuleId==='P1-12' && /def markov_distribution\(/.test(source) ? 'rp1_12_markov.html' : null;
  for(const id of ids){
  if(id!==notebookId&&!matches.some(m=>m[1]===id))continue;
  addAtlasPlotHost(parent,id,moduleId,'listing');
  }
}
function addAtlasPlotHost(parent,id,moduleId,origin){
  const title=({'at_06_degree.html':'Stopień odwzorowania sfery','at_05_homology.html':'Cykle i brzegi','at_04_covering.html':'Podnoszenie drogi','at_04_homotopy.html':'Homotopia dróg','alg_22_grassmann.html':'Rozmaitość Grassmanna','alg_17_jordan.html':'Geometria postaci Jordana','alg_15_qr.html':'Geometria rozkładu QR','alg_15_svd.html':'Geometria rozkładu SVD','alg_14_eigenvectors.html':'Wartości i wektory własne','alg_13_gram_schmidt.html':'Ortogonalizacja Grama–Schmidta','alg_13_projection.html':'Rzut ortogonalny na płaszczyznę','am2_40_divcurl.html':'Dywergencja i rotacja','am2_26_lagrange.html':'Mnożniki Lagrange’a','am2_22_local_implicit.html':'Lokalny wykres sfery','am2_20_hessian.html':'Wartości własne hesjanu','am2_24_local_volume.html':'Lokalny wkład','am2_24_signed_volume.html':'Objętość ze znakiem','am2_28_darboux.html':'Sumy Darboux','am2_28_riemann.html':'Sumy Riemanna','am2_29_lebesgue.html':'Całka Lebesgue’a','am2_26_layers.html':'Przekroje poziome','am2_26_gram.html':'Macierz Grama','am2_27_tubes.html':'Otoczenia poprzeczne','am2_29_arclength.html':'Parametr długości łuku','am2_29_oscillations.html':'Próg prostowalności','am2_29_cantor.html':'Funkcja Cantora','am2_30_sections.html':'Przekroje bryły','am2_30_jacobian.html':'Lokalna zmiana pola','am2_30_curvilinear_cells.html':'Komórki walcowe i sferyczne','am2_33_spherical_cap.html':'Czasza sferyczna','am2_33_torus.html':'Torus','am2_37_surface_projection.html':'Pole powierzchni','am2_36_curtain.html':'Pole pionowej powierzchni','am2_37_density.html':'Zmienna gęstość powierzchniowa','am2_39_circulation.html':'Całka krzywoliniowa skierowana','am2_39_flux.html':'Strumień przez paraboloidę','am2_40_stokes.html':'Twierdzenie Stokesa','am2_40_gauss.html':'Twierdzenie Gaussa–Ostrogradskiego','am2_40_green.html':'Twierdzenie Greena'})[id];
  const is2D=['at_22_compact_support.html','at_22_borel_moore.html','at_21_annulus_field.html','at_19_fixed_index.html','at_11_intersection.html','at_08_cup.html','at_05_homology.html','at_04_covering.html','at_04_homotopy.html','alg_17_jordan.html','alg_15_qr.html','alg_15_svd.html','alg_14_eigenvectors.html','am2_26_lagrange.html','am2_40_divcurl.html','am2_29_oscillations.html','am2_29_cantor.html','am2_30_jacobian.html','am2_39_circulation.html','am2_40_green.html'].includes(id);
  const plotKind=origin==='atlas'||id.startsWith('rp2_')?'wykres':is2D?'wykres 2D':'wykres 3D';
  const caption=ATLAS_CHAPTER_PLOT_TITLES[id]||title;
  const standalone=["ani4_tropical_newton.html","ani4_metric_graph_laplacian.html","ani1_anisotropic_ball.html","ani1_amice_coefficients.html","ani1_entire_newton.html","ani3_orthogonality.html","ani4_berkovich_types.html","ani4_annulus_retraction.html","ani4_tate_skeleton.html","ani2_haar_partition.html","ani2_haar_wavelets.html","ani2_fourier_ball.html","ani3_spherical_completeness.html","ani1_derivative_counterexamples.html","ani1_c0_truncation.html","ani1_pointwise_vs_uniform.html","ani1_contraction.html","ani1_locally_constant.html","ani1_power_radius.html","ani1_lc_convergence.html","tcn_padic_tree.html","tcn_ultrametric_balls.html","tcn_newton_polygon.html","tcn_hahn_levi_civita.html","gw_46_blossom_contraction.html","gw_45_tournament_path.html","gw_44_avl_rotations.html","gw_01_graph_products.html","gw_02_reidemeister.html","gw_04_seifert.html","gw_18_borromean.html","gw_19_tait_checkerboard.html","gw_20_tubular_trefoil.html","gw_18_hopf_surface.html","gw_18_mirror.html","gw_18_braid_closure.html","gw_18_fox.html","gw_11_planar_dual.html","gw_10_minor.html","gw_18_wirtinger.html","gw_22_connected_sum.html","gw_21_satellite.html","gw_21_jsj_graph.html","gw_21_jsj_loop.html","gw_18_kauffman.html","gw_20_figure_eight.html","gw_20_dehn_slope.html","gw_13_annulus.html","gw_13_genus2.html","gw_16_skeleton_homology.html","gw_22_hopf_link.html","gw_08_cycle_spectrum.html","gw_01_havel.html","gw_05_konig.html","gw_43_random_walk.html","gw_08_hodge.html","gw_15_morse_collapse.html","gw_12_tutte.html","gw_40_dinic.html","gw_40_edmonds_karp.html","gw_38_floyd_warshall.html","gw_38_bellman_ford.html","gw_08_kirchhoff.html","gw_10_kuratowski.html","gw_37_tarjan_low.html","gw_05_hall.html","gw_topological.html","gw_matching.html","gw_maxflow.html","gw_coloring.html","gw_astar.html","gw_dijkstra.html","gmk_15_spherical_circumcircle.html","gmk_37_hyperbolic_ceva_menelaus.html","gmk_28_elliptic_ceva_menelaus.html","gmk_18_spherical_ceva_menelaus.html","gmk_35_hyperbolic_triangle_centers.html","gmk_23_elliptic_triangle_centers.html","gmk_13_spherical_triangle_centers.html","gmk_03_euclidean_triangle_centers.html","gmk_51_pascal_dynamic.html","gmk_42_affine_shear.html","gmk_32_hyperbolic_parallel.html","gmk_41_inversion_point.html","gmk_08_ceva_concurrence.html","gmk_08_euler_ninepoints.html","gmk_34_hyperboloid_projections.html","gmk_34_hyperboloid_geodesic.html","gmk_19_sphere_regular_tiles.html","gmk_16_spherical_polar.html","gmk_15_spherical_incircle.html","gmk_13_spherical_triangle.html","gmk_11_sphere_arc_chord.html","gmk_48_desargues_space.html","gmk_45_simplex_barycenter.html","gmk_51_quadric_rulings.html","gmk_44_quadrics_cylinders.html","gmk_44_quadrics_parabolic.html","gmk_44_quadrics_central.html","gmk_21_antipodal_quotient.html","gmk_33_horocycle_limit.html","gmk_44_cone_sections.html","gmk_51_conic_charts.html","rp4_21_partial_pooling.html","rp4_27_normal_qq.html","dg_02_flow_commutator.html","am1_20_takagi.html","gmt_03_koch.html","gmt_03_sierpinski.html","alg_04_whitney_umbrella.html","alg_06_cayley_cubic.html","alg_05_exceptional_curve_chain.html","dg_13_revolution_torus_geodesics.html","dg_14_catenoid_helicoid.html","dg_01_torus_tangent.html","dg_11_minkowski_boost.html","dg_14_geodesic_ball_areas.html","dg_19_klein_models.html","dg_19_birth_death.html","dg_18_morse_coordinates.html","dg_18_morse_sublevels.html","dg_18_reeb_torus.html","dg_18_saddle_flow.html","dg_18_morse_circle_complex.html","dg_17_zero_index.html","dg_17_sphere_fields.html","dg_15_sard_map.html","dg_15_transverse_parabola.html","dg_15_boundary_transversality.html","dg_15_morse_perturbation.html","dg_16_tubular_circle.html","dg_14_principal_curvatures.html","dg_14_surface_curvatures.html","dg_14_jacobi_fields.html","dg_14_cone_cylinder_holonomy.html","dg_14_sphere_holonomy.html","dg_14_geodesic_triangles.html","dg_11_flrw_expansion.html","dg_14_flrw_friedmann.html","dg_14_flrw_conformal_light.html","dg_11_flamm_paraboloid.html","dg_13_schwarzschild_orbits.html","dg_13_schwarzschild_light.html","dg_13_sphere_exponential.html","dg_13_sphere_geodesics.html","dg_13_flat_torus_cut_locus.html","dg_13_hyperbolic_models.html","dg_10_partition_of_unity.html","dg_10_angle_form_period.html","dg_10_annulus_boundary_orientation.html","dg_01_mobius_normal.html","dg_01_stereographic.html","dg_01_line_bundles.html","dg_12_parallel_transport.html","at_04_cw_sphere.html","at_05_barycentric_subdivision.html","at_05_prism_operator.html","at_05_local_homology_star.html","at_06_mapping_cylinder.html","at_14_whitehead_half.html","at_12_spectral_pages.html","at_35_one_point_compactification.html","at_26_elliptic_degeneration.html","at_07_local_trivialization.html","at_04_cover_monodromy.html","at_01_circle_cone.html","al_27_spin2_cover.html","al_27_two_reflections.html","al_21_matrix_exp.html","al_06_determinant.html","al_04_change_basis.html","al_03_kernel_image.html","al_02_quotient.html","ha_24_regularities.html","ha_23_littlewood_paley.html","ha_20_poisson_extension.html","ha_18_uncertainty.html","ha_16_heat_multiplier.html","ha_14_calderon_zygmund.html","ha_12_hilbert.html","ha_09_maximal.html","ha_07_dft.html","ha_06_rectangular_fourier.html","ha_03_three_methods.html","ha_03_kernels.html","dt_03_delta.html","dt_03_oscillations.html","dt_03_cauchy_pv.html","kat_iloraz.html","gw_19_tait_duality_archive.html","gw_23_plumbing_chain_archive.html","gw_25_kirby_basis_archive.html","gw_bst.html","gw_02_red_black.html","gw_02_fundamental_cycles_archive.html","gw_02_trees_forests.html","gw_02_rooted_tree.html","gw_02_bridges.html","gw_03_hierholzer.html","gw_05_hamilton.html","gw_05_dirac.html","gw_03_euler_hamilton.html","gw_02_prufer.html","gw_39_prim.html","gw_09_planar_faces_archive.html","gw_18_torus_knots_links_archive.html","gw_37_bfs_dfs_archive.html","gw_39_kruskal_archive.html","lie_01_dynkin_archive.html","lie_10_sl3_symmetric_weights_archive.html","lie_01_rank_two_roots_archive.html","lie_01_weyl_reflections_archive.html","op_09_resolvent_norm_archive.html","op_09_spectral_power_norms_archive.html","op_12_dunford_contours_static.html","op_21_nevanlinna_pick_archive.html","me_06_quadratic_simple_archive.html","me_17_lebesgue_decomposition_archive.html","tg_03_biquadratic_lattice_archive.html","tg_09_cyclotomic_eight_archive.html","tg_10_frobenius_f8_archive.html","tg_11_pentagon_construction_archive.html","tg_12_cubic_discriminant_archive.html","pde_24_burgers_riemann_archive.html","pde_25_blowup_archive.html","pde_27_fisher_wave_archive.html","pde_29_obstacle_archive.html","pde_30_homogenization_archive.html","pde_03_disk_dirichlet_archive.html","pde_04_heat_modes_archive.html","pde_05_wave_modes_archive.html","pde_18_square_membrane_archive.html","alg_21_toric_singularities_archive.html","alg_04_elliptic_group_archive.html","alg_12_double_fiber_archive.html","alg_19_torsion_archive.html","alg_21_lattice_points_archive.html","alg_24_torus_orbits_archive.html","alg_16_segre_chart_archive.html","am1_03_nested_intervals_archive.html","am1_08_tail_bounds_archive.html","am1_15_continuity_archive.html","am1_16_uniform_continuity_archive.html","am1_15_square_inverse_archive.html","am1_18_function_powers_archive.html","am1_21_secant_archive.html","am1_22_mean_value_archive.html","am1_23_higher_derivatives_archive.html","am1_24_taylor_exp_archive.html","am1_25_cubic_extrema_archive.html","am1_21_discontinuous_derivative_archive.html","am1_30_riemann_darboux_archive.html","am1_34_integral_applications_archive.html","am1_36_lebesgue_concentration_archive.html","am2_38_oriented_form_archive.html","am2_39_two_paths_archive.html","gmt_03_cantor_iterations_archive.html","am1_05_complex_product_archive.html","am1_06_sequence_archive.html","am1_10_rearrangements_archive.html","am1_26_jensen_archive.html","alg_18_saddle_section_archive.html","am1_37_quadrature_archive.html","am2_12_bernstein_archive.html","am2_12_runge_archive.html","al_09_quadratic_forms.html","al_17_gershgorin.html","rtpc_bochner.html","rtpc_lebesgue_stieltjes.html","rtpc_kh.html","it_riemann_stieltjes.html","kat_nerw.html","kat_yoneda.html","kat_inverse.html","kat_direct.html","kat_pullback.html","kat_pushout.html","kat_equalizer.html","kat_adjunction.html","kat_lokalizacja.html","kat_kan.html","kat_15_monada.html","ha_dirichlet.html","ha_gibbs.html","ha_fourier_fejer.html","dt_15_radial_disk_static.html","dt_16_paley_wiener_static.html","dt_convolution.html","dt_regularization.html","dt_surface_jump.html","ag_surface_degeneration.html","d4_e8.html","lie_sl2_weights.html","dt_dirac_comb.html","dt_heaviside.html","dt_modulation.html","dt_wavefront.html","at_10_hawaiian_earring.html","at_10_solenoid.html","at_torus_retraction.html","at_10_nerve.html","aa_02_cosets.html","aa_03_dihedral.html","aa_25_cube.html","aa_25_diagonals.html","aa_26_quaternions.html","aa_26_cover.html","aa_06_semidirect.html","aa_07_cayley.html","aa_07_decomposition.html","af_12_norms.html","af_13_projection.html","af_26_convexity.html","af_26_smoothness.html","af_06_hahn_banach.html","af_07_polar.html","af_07_separation.html","af_09_krein_milman.html","ag_02_domkniecie.html","ag_03_bezout.html","ag_01_stozek_styczny.html","ag_02_normalizacja.html","ag_01_rozdmuchanie.html","ag_02_wezel.html","ag_03_ostrze.html","ag_03_powierzchnia_osobliwa.html","ag_01_przeciecia.html","rrz_14_resonance.html","rrz_17_floquet.html","rrz_18_green.html","rrz_19_sturm_modes.html","rrz_20_bratu.html","rrz_22_imaginary_spectrum.html","rrz_23_damped_pendulum.html","rrz_25_center_manifold.html","rrz_29_pendulum_separatrix.html","rrz_31_adaptive_step.html","rrz_32_multistep_modes.html","rrz_02_logistic.html","rrz_28_hopf.html","rrz_33_stiff.html","rrz_33_oscillator.html","rrz_34_bvp.html","ru_01_rl_kernel.html","ru_02_rl_caputo.html","ru_03_gl_weights.html","ru_04_fractional_laplacian.html","ru_05_fractional_oscillator.html","ru_07_mittag_leffler.html","ru_11_subdiffusion.html","ru_12_gl_convergence.html","gmk_56_spherical_isometries.html","gmk_58_elliptic_isometries.html","gmk_57_hyperbolic_isometries.html","gmk_39_farey_models.html","gmk_39_regular_tilings.html","gmk_39_saccheri.html","gmk_18_spherical_euler.html","gmk_41_mobius.html","gmk_48_pappus.html"].includes(id);
  const openLabel='Otwórz '+plotKind+(standalone?'':' (Plotly)')+(caption?' — '+caption:'');
  const host=document.createElement('div'),button=document.createElement('button');
  host.className='atlas-plot-host';host.dataset.plotId=id;host.dataset.plotOrigin=origin;
  button.className='ghost-btn atlas-plot-toggle';button.type='button';button.textContent=openLabel;
  button.setAttribute('aria-expanded','false');
  const stage=document.createElement('div'),tools=document.createElement('div');
  const resize=document.createElement('button'),stageTitle=document.createElement('span');
  stage.className='atlas-plot-stage';stage.hidden=true;
  tools.className='atlas-plot-tools';resize.className='ghost-btn atlas-plot-size';
  stageTitle.className='atlas-plot-stage-title';stageTitle.textContent=caption||moduleId;
  stage.setAttribute('role','region');stage.setAttribute('aria-label',caption||('Wykres '+moduleId));
  resize.type='button';resize.textContent='Powiększ wykres';
  tools.append(resize,stageTitle);stage.append(tools);
  const expanded=()=>stage.classList.contains('atlas-plot-expanded');
  function setExpanded(open,focus=true){
    if(open===expanded())return;
    stage.classList.toggle('atlas-plot-expanded',open);
    resize.textContent=open?'Wróć do tekstu':'Powiększ wykres';
    // Keep the frame connected in both modes: moving it or assigning a
    // different source would reset the sliders, plot camera and animation.
    if(open&&typeof stage.showPopover==='function'){
      stage.setAttribute('popover','auto');
      try{stage.showPopover();}catch{stage.removeAttribute('popover');}
    }else if(!open&&stage.hasAttribute('popover')){
      if(stage.matches(':popover-open'))stage.hidePopover();
      stage.removeAttribute('popover');
    }
    if(focus)resize.focus({preventScroll:true});
  }
  resize.addEventListener('click',()=>setExpanded(!expanded()));
  stage.addEventListener('toggle',event=>{
    if(event.target===stage&&event.newState==='closed'&&expanded()&&!stage.matches(':popover-open'))setExpanded(false);
  });
  stage.addEventListener('keydown',event=>{
    if(event.key==='Escape'&&expanded()){event.preventDefault();setExpanded(false);}
  });
  let frame=null;
  button.addEventListener('click',()=>{
    if(frame){
      setExpanded(false,false);frame.remove();frame=null;stage.hidden=true;button.textContent=openLabel;
      button.setAttribute('aria-expanded','false');return;
    }
    frame=document.createElement('iframe');
    frame.title='Interaktywny '+plotKind+' — '+moduleId+(caption?' — '+caption:'');
    frame.setAttribute('sandbox','allow-scripts');
    frame.referrerPolicy='no-referrer';
    frame.className='atlas-plot-frame';
    const recoveredParts={'at_annulus_retraction.html':6,'at_circle_cover_helix.html':3,'ag_surface_degeneration.html':7}[id];
    if(recoveredParts){
      const target=frame;
      target.srcdoc='<p>Wczytywanie ilustracji…</p>';
      Promise.all(Array.from({length:recoveredParts},(_,i)=>fetch('/assets/plots/'+id.replace(/\.html$/,'.part'+i+'.txt')).then(r=>{if(!r.ok)throw Error(r.status);return r.text()}))).then(parts=>{if(frame===target)target.srcdoc=parts.join('')}).catch(()=>{if(frame===target)target.srcdoc='<p>Nie udało się wczytać ilustracji.</p>'});
    }else frame.src=standalone?'/assets/plots/'+encodeURIComponent(id):'/assets/plots/viewer.html?id='+encodeURIComponent(id);
    stage.append(frame);stage.hidden=false;button.textContent='Zamknij '+plotKind+(caption?' — '+caption:'');
    button.setAttribute('aria-expanded','true');
  });
  host.append(button,stage);parent.append(host);
}

// Limit expensive dynamic figure requests, independently of static SVGs.
const TIKZ_CONCURRENCY=3, tikzQueue=[], tikzActive=new Set();
let tikzPumpScheduled=false,tikzObserver=null;
function scheduleTikzPump(){
  if(tikzPumpScheduled)return;
  tikzPumpScheduled=true;
  queueMicrotask(()=>{
    tikzPumpScheduled=false;
    pumpTikzQueue();
  });
}
function pumpTikzQueue(){
  while(tikzActive.size<TIKZ_CONCURRENCY && tikzQueue.length){
    const job=tikzQueue.shift();
    if(!job.figure.isConnected){job.resolve();continue;}
    tikzActive.add(job);
    if(!tikzObserver){
      tikzObserver=new MutationObserver(()=>{
        for(const active of tikzActive)
          if(!active.figure.isConnected)active.controller.abort();
      });
      tikzObserver.observe(document.documentElement,{childList:true,subtree:true});
    }
    runTikzFigure(job).finally(()=>{
      tikzActive.delete(job);job.resolve();scheduleTikzPump();
    });
  }
  if(!tikzActive.size && !tikzQueue.length && tikzObserver){
    tikzObserver.disconnect();tikzObserver=null;
  }
}
function loadTikzFigure(figure,source,moduleId,skipStatic=false){
  const entry=!skipStatic&&typeof atlasTikzPreviews!=='undefined'?atlasTikzPreviews.get(source.replace(/\r\n/g,'\n')):null;
  if(entry){
    const image=document.createElement('img');image.src='/assets/figures/'+entry.file;image.alt=entry.alt;
    image.onerror=()=>{
      if(figure.isConnected && image.parentNode===figure)loadTikzFigure(figure,source,moduleId,true);
    };
    figure.replaceChildren(image);return Promise.resolve();
  }
  const status=document.createElement('figcaption');status.textContent='Składanie rysunku…';status.setAttribute('role','status');figure.replaceChildren(status);
  // Parsing builds a detached fragment synchronously. Start only after it
  // has been inserted; obsolete queued figures never reach the backend.
  return new Promise(resolve=>{
    tikzQueue.push({figure,source,moduleId,status,resolve,controller:new AbortController()});
    scheduleTikzPump();
  });
}
function displayTikzBlob(figure,blob,moduleId,signal){
  const objectUrl=URL.createObjectURL(blob);
  return new Promise((resolve,reject)=>{
    const image=document.createElement('img');image.alt='Rysunek matematyczny z rozdziału '+moduleId;
    let settled=false;
    const finish=error=>{
      if(settled)return;
      settled=true;
      image.onload=null;image.onerror=null;
      signal.removeEventListener('abort',cancel);
      URL.revokeObjectURL(objectUrl);
      if(error)reject(error);else resolve();
    };
    const cancel=()=>{image.removeAttribute('src');finish();};
    image.onload=()=>finish();
    image.onerror=()=>finish(new Error('Nie udało się odczytać obrazu rysunku.'));
    signal.addEventListener('abort',cancel,{once:true});
    if(signal.aborted || !figure.isConnected){cancel();return;}
    image.src=objectUrl;figure.replaceChildren(image);
  });
}
async function runTikzFigure({figure,source,moduleId,status,controller}){
  const signal=controller.signal;
  const current=()=>!signal.aborted&&figure.isConnected;
  try{
    const digest=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(source.replace(/\r\n/g,'\n')));
    if(!current())return;
    const id=Array.from(new Uint8Array(digest),b=>b.toString(16).padStart(2,'0')).join('');
    const url='/api/modules/'+encodeURIComponent(moduleId)+'/figures/'+id+'.png';
    const response=await fetch(url,{signal});
    if(!current())return;
    if(!response.ok){const error=await response.json();throw new Error(error.detail||'Nie udało się załadować rysunku.');}
    const blob=await response.blob();
    if(!current())return;
    await displayTikzBlob(figure,blob,moduleId,signal);
  }catch(error){
    if(!current())return;
    status.textContent=error.message;
    figure.replaceChildren(status);
    const details=document.createElement('details'),summary=document.createElement('summary'),code=document.createElement('pre');
    summary.textContent='Pokaż źródło rysunku';code.textContent=source;details.append(summary,code);figure.append(details);
    const retry=document.createElement('button');retry.className='ghost-btn';retry.textContent='Ponów składanie rysunku';retry.onclick=()=>loadTikzFigure(figure,source,moduleId);figure.append(retry);
  }
}
