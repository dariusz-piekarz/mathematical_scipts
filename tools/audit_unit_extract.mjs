#!/usr/bin/env node
// Read-only lexical prototype. No macro expansion, no status inference.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';

export const PARSER_VERSION = "lexical-0.2";

function scan(source) {
  const mathematical = new Map(Object.entries({
    definicja:"definition",definition:"definition",twierdzenie:"theorem",theorem:"theorem",
    lemat:"lemma",lemma:"lemma",wniosek:"corollary",corollary:"corollary",
    stwierdzenie:"proposition",proposition:"proposition",proof:"proof",dowod:"proof",
    przyklad:"example",example:"example",kontrprzyklad:"counterexample",counterexample:"counterexample",
    uwaga:"remark",remark:"remark",obserwacja:"remark",fakt:"proposition",
    figure:"figure",table:"table",tikzpicture:"figure"
  }));
  const structural = new Set("document enumerate itemize description equation equation* align align* aligned gather gather* gathered multline multline* split cases array matrix pmatrix bmatrix Bmatrix vmatrix Vmatrix smallmatrix psmallmatrix bsmallmatrix Bsmallmatrix vsmallmatrix Vsmallmatrix center flushleft flushright minipage tabular tabular* longtable subfigure subtable theoremstyle math displaymath alignedat alignat alignat*".split(" "));
  const opaque = new Set(["verbatim","verbatim*","Verbatim","lstlisting","minted"]);
  const risky = new Set(["newcommand","renewcommand","providecommand","newenvironment","renewenvironment","newtheorem","def","gdef","edef","xdef","let","catcode","csname","input","include","includeonly","scantokens","directlua","if","ifx","ifnum","ifdefined","ifcsname","else","fi","ExplSyntaxOn","makeatletter","makeatother"]);
  const referenceCommands = new Set(["ref","eqref","pageref","autoref","cref","Cref","nameref","vref","atlasref"]);
  const nodes = [], diagnostics = [], stack = [], commands = [];
  let i=0, braces=[];
  function diagnostic(code,start,end,detail) {diagnostics.push({code,start,end,detail});}
  function trivia(pos) {
    for(;;) {
      while(pos<source.length && /\s/.test(source[pos])) pos++;
      if(source[pos]!=="%") return pos;
      const nl=source.indexOf("\n",pos);
      pos=nl<0?source.length:nl+1;
    }
  }
  function arg(pos) {
    const start=trivia(pos);
    const m=/^\{([^{}\\%\r\n]*)\}/.exec(source.slice(start));
    return m?{value:m[1],end:start+m[0].length}:null;
  }
  function add(env,start,headerEnd) {
    const kind=mathematical.get(env)||mathematical.get(env.replace(/\*$/,""))||
      (opaque.has(env)?"opaque":structural.has(env)?"structural":"unknown");
    const id=nodes.length;
    nodes.push({id,environment:env,kind,start,headerEnd,end:null,parent:stack.at(-1)??null,labels:[],references:[]});
    if(kind==="unknown") diagnostic("unknown_environment",start,headerEnd,env);
    return id;
  }
  while(i<source.length) {
    const ch=source[i];
    if(ch==="%") {const nl=source.indexOf("\n",i); i=nl<0?source.length:nl+1;continue;}
    if(ch==="{") {braces.push(i++);continue;}
    if(ch==="}") {if(!braces.length)diagnostic("unmatched_brace",i,i+1,"}");else braces.pop();i++;continue;}
    if(ch!=="\\") {i++;continue;}
    const start=i++;
    const match=/^[A-Za-z@]+/.exec(source.slice(i));
    if(!match) {if(i<source.length)i++;else diagnostic("dangling_escape",start,i,"");continue;}
    const name=match[0]; i+=name.length;
    if(name==="verb"||name==="lstinline") {
      if(source[i]==="*")i++;
      if(name==="lstinline"&&source[i]==="[") {
        diagnostic("unsupported_inline_listing_options",start,i+1,name);
        const nl=source.indexOf("\n",i);i=nl<0?source.length:nl+1;continue;
      }
      const delim=source[i];
      if(!delim||/\s/.test(delim)) {diagnostic("invalid_inline_verbatim",start,i,name);continue;}
      const end=source.indexOf(delim,i+1), nl=source.indexOf("\n",i+1);
      if(end<0||(nl>=0&&nl<end)){diagnostic("unterminated_inline_verbatim",start,nl<0?source.length:nl,name);i=nl<0?source.length:nl+1;}
      else i=end+1;
      continue;
    }
    if(name==="begin"||name==="end"||name==="label"||referenceCommands.has(name)) {
      if(referenceCommands.has(name)&&source[i]==="*")i++;
      const a=arg(i);
      if(!a){diagnostic("unsupported_command_argument",start,i,name);continue;}
      i=a.end;
      const value=a.value.trim();
      // In a macro declaration, \atlasref is a control sequence being
      // defined, not a reference. A simple literal target alone is not
      // evidence of dependency semantics.
      if(name==="atlasref" && !/^[^{}\s]+::[^{}\s]+$/.test(value)){
        diagnostic("unresolved_qualified_reference",start,i,value);
        continue;
      }
      if(name==="begin"){
        const id=add(value,start,i);
        if(opaque.has(value)){
          const marker="\\end{"+value+"}";
          // A closing marker embedded inside code is not trusted.
          let at=source.indexOf(marker,i), end=-1;
          while(at>=0){
            const line=source.lastIndexOf("\n",at-1)+1;
            const next=source.indexOf("\n",at+marker.length);
            const tail=source.slice(at+marker.length,next<0?source.length:next);
            if(/^[ \t\r]*$/.test(source.slice(line,at))&&/^[ \t\r]*$/.test(tail)){end=at+marker.length;break;}
            at=source.indexOf(marker,at+marker.length);
          }
          if(end<0){diagnostic("unterminated_opaque_environment",start,source.length,value);end=source.length;}
          nodes[id].end=end;i=end;
        }else stack.push(id);
      }else if(name==="end"){
        if(!stack.length||nodes[stack.at(-1)].environment!==value){
          diagnostic("mismatched_environment_end",start,i,value);
        }else nodes[stack.pop()].end=i;
      }else {
        const owner=stack.at(-1)??null;
        const entry={command:name,value,start,end:i,owner};
        commands.push(entry);
        if(owner!==null)nodes[owner][name==="label"?"labels":"references"].push(value);
      }
    }else if(risky.has(name)||/^if[A-Za-z]+$/.test(name)){
      diagnostic("expansion_not_resolved",start,i,name);
    }
  }
  for(const id of stack){nodes[id].end=source.length;diagnostic("unclosed_environment",nodes[id].start,source.length,nodes[id].environment);}
  for(const pos of braces)diagnostic("unclosed_brace",pos,pos+1,"{");
  const labels=new Map();
  for(const cmd of commands.filter(x=>x.command==="label")){
    if(labels.has(cmd.value))diagnostic("duplicate_label",cmd.start,cmd.end,cmd.value);
    else labels.set(cmd.value,cmd);
  }
  // Disjoint leaf ranges preserve every byte, including free text.
  const cuts=[...new Set([0,source.length,...nodes.flatMap(n=>[n.start,n.end])])].sort((a,b)=>a-b);
  const segments=[];
  for(let k=1;k<cuts.length;k++){
    const start=cuts[k-1],end=cuts[k];
    if(end===start)continue;
    const owner=nodes.filter(n=>n.start<=start&&end<=n.end).at(-1)?.id??null;
    const kind=owner===null?"unclassified_context":nodes[owner].kind;
    segments.push({start,end,owner,kind});
  }
  return {nodes,segments,commands,diagnostics,semantic_coverage:"unverified"};
}

function selfTest(){
 const cases=[];
 function check(name,condition){if(!condition)throw Error(name);cases.push(name);}
 const s=String.raw`Tekst ą
% \begin{proof} ukryty
\begin
 {lemat}\label{x}\begin{equation}\label{eq:a} a=1\end{equation}\end{lemat}
\begin{proof} \% \ref{x} \verb|\end{proof}| \end{proof}
\begin{lstlisting}
\end{proof}
\label{fake}
\end{lstlisting}
\begin{nieznane}a\end{nieznane}
`;
 const a=scan(s);
 check("comment ignored",a.nodes.filter(n=>n.kind==="proof").length===1);
 check("nested ranges",a.nodes[1].parent===0);
 check("separate result/proof",a.nodes[2].kind==="proof"&&a.nodes[2].parent===null);
 check("label owned by equation",a.nodes[1].labels[0]==="eq:a");
 check("references",a.nodes[2].references[0]==="x");
 check("opaque fake label ignored",!a.commands.some(c=>c.value==="fake"));
 check("unknown diagnosed",a.diagnostics.some(d=>d.code==="unknown_environment"));
 check("all source accounted",a.segments.map(x=>s.slice(x.start,x.end)).join("")===s);
 check("outside preserved",a.segments.some(x=>x.kind==="unclassified_context"));
 check("mismatch diagnosed",scan(String.raw`\begin{proof}\end{lemat}`).diagnostics.some(d=>d.code==="mismatched_environment_end"));
 check("unclosed diagnosed",scan(String.raw`\begin{proof}x`).diagnostics.some(d=>d.code==="unclosed_environment"));
 check("duplicates diagnosed",scan(String.raw`\label{x}\label{x}`).diagnostics.some(d=>d.code==="duplicate_label"));
 check("macro diagnostic",scan(String.raw`\newcommand{\foo}{bar}`).diagnostics.some(d=>d.code==="expansion_not_resolved"));
 check("unclosed braces",scan("{").diagnostics.some(d=>d.code==="unclosed_brace"));
 check("no mathematical status",a.semantic_coverage==="unverified");
 check("unterminated verb",scan(String.raw`\verb|hello`).diagnostics.some(d=>d.code==="unterminated_inline_verbatim"));
 check("escaped slash does not begin env",scan(String.raw`\\begin{proof}`).nodes.length===0);
 check("psmallmatrix classified",scan(String.raw`\begin{psmallmatrix}1\end{psmallmatrix}`).nodes[0].kind==="structural");
 check("qualified reference target",scan(String.raw`\atlasref{GT-04::thm:x}{opis}`).commands[0].value==="GT-04::thm:x");
 check("unresolved qualified reference diagnosed",scan(String.raw`\atlasref{nieznany}{opis}`).diagnostics.some(d=>d.code==="unresolved_qualified_reference"));
 check("deterministic",JSON.stringify(scan(s))===JSON.stringify(a));
 return cases;
}

function git(root,...args){return execFileSync("git",["-C",root,...args],{maxBuffer:64*1024*1024});}
function sha256(bytes){return createHash("sha256").update(bytes).digest("hex");}
export function extract(root,ref,path){
  const revision=git(root,"rev-parse","--verify","--end-of-options",ref+"^{commit}").toString().trim();
  const catalog=JSON.parse(git(root,"show",revision+":catalog/books.json").toString("utf8"));
  const owners=catalog.books.filter(b=>b.chapters.includes(path));
  if(owners.length!==1)throw Error("path must identify exactly one active catalog chapter");
  const raw=git(root,"show",revision+":"+path);
  const source=raw.toString("utf8");
  if(!Buffer.from(source,"utf8").equals(raw))throw Error("invalid UTF-8 input");
  const blob=git(root,"rev-parse","--verify",revision+":"+path).toString().trim();
  const result=scan(source);
  const bytes=pos=>Buffer.byteLength(source.slice(0,pos),"utf8");
  const range=(start,end)=>[bytes(start),bytes(end)];
  const occurrence=id=>id===null?null:revision+":"+path+":"+bytes(result.nodes[id].start)+":"+bytes(result.nodes[id].end);
  return {
    revision,path,book:owners[0].id,source_blob:blob,parser_version:PARSER_VERSION,
    source_bytes:raw.length,semantic_coverage:"unverified",
    limitations:"Lexical ranges only; macro expansion, semantic coverage, owner assignment, dependency completeness and mathematical correctness are unverified.",
    units:result.nodes.map(n=>({
      occurrence_id:occurrence(n.id),unit_id:null,kind:n.kind,environment:n.environment,
      path,source_blob:blob,parser_version:PARSER_VERSION,range_bytes:range(n.start,n.end),
      labels:n.labels,references:n.references,parent_occurrence:occurrence(n.parent),
      owner_result_id:null,content_sha256:sha256(raw.subarray(...range(n.start,n.end))),
      coverage_state:n.kind==="unknown"?"unresolved":"candidate"
    })),
    segments:result.segments.map(s=>({range_bytes:range(s.start,s.end),owner:occurrence(s.owner),kind:s.kind})),
    commands:result.commands.map(c=>({command:c.command,value:c.value,range_bytes:range(c.start,c.end),owner:occurrence(c.owner)})),
    diagnostics:result.diagnostics.map(d=>({code:d.code,range_bytes:range(d.start,d.end),detail:d.detail}))
  };
}
function main(args){
  if(args.length===1&&args[0]==="--self-test"){
    const cases=selfTest();console.log(JSON.stringify({passed:cases.length,cases},null,2));return;
  }
  if(args.length!==3)throw Error("usage: node tools/audit_unit_extract.mjs ROOT REF CHAPTER | --self-test");
  console.log(JSON.stringify(extract(...args),null,2));
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
  try{main(process.argv.slice(2));}catch(e){console.error("audit_unit_extract: "+e.message);process.exitCode=2;}
}
export { scan, selfTest };
