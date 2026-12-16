/* No network requests or external scripts. All interaction uses the study frozen at build time. */
(() => {
  "use strict";
  const id = name => document.getElementById(name);
  const all = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const by = (sel, root = document) => root.querySelector(sel);
  const element = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  };
  const svg = name => {
    const ns = "http://www.w3.org/2000/svg";
    const icon = document.createElementNS(ns, "svg");
    const use = document.createElementNS(ns, "use");
    use.setAttribute("href", "#i-" + name);
    icon.setAttribute("viewBox", "0 0 24 24");
    for (const [k,v] of Object.entries({class:"icon", fill:"none", stroke:"currentColor",
      "stroke-width":"1.75", "stroke-linecap":"round", "stroke-linejoin":"round", "aria-hidden":"true"})) icon.setAttribute(k,v);
    icon.append(use);
    return icon;
  };
  const link = (href, text, cls="text-link") => {
    const a=element("a",cls,text);
    a.setAttribute("href",href);
    return a;
  };
  const model = JSON.parse(id("data").textContent);
  const reader = id("reader");
  const readerScroll = id("reader-scroll");
  const movie = id("movie");
  const fmt = n => n.toLocaleString("en-US");
  const kb = n => n<1000 ? n+" bytes" : n<1e6 ? (n/1000).toFixed(1)+" KB" : (n/1e6).toFixed(2)+" MB";
  let library = null;
  const docs = () => library ||= JSON.parse(id("documents").textContent);
  let flashTimer;
  function notify(s) {
    clearTimeout(flashTimer);
    id("toast").textContent = id("reader-toast").textContent = "";
    const box = id(reader.open ? "reader-toast" : "toast");
    box.textContent=s;
    flashTimer=setTimeout(()=>box.textContent="",2800);
  }
  async function copy(value) {
    try {
      await navigator.clipboard.writeText(value);
      notify("Copied to the clipboard");
    } catch {
      const field=element("textarea");
      field.value=value;
      field.style.cssText="position:fixed;top:2px;left:-6000px";
      const previous=document.activeElement;
      (reader.open?reader:document.body).append(field);
      field.select();
      let done=false;
      try { done=document.execCommand("copy"); } catch { /* old local file viewer */ }
      field.remove();
      previous?.focus({preventScroll:true});
      notify(done?"Copied to the clipboard":"Select the text to copy it in this browser.");
    }
  }
  function base64Blob(encoded, type) {
    encoded=encoded.replace(/\s+/g,"");
    if (Uint8Array.fromBase64) return new Blob([Uint8Array.fromBase64(encoded)],{type});
    const chunks=[];
    for (let i=0;i<encoded.length;i+=524288) {
      const raw=atob(encoded.slice(i,i+524288));
      const part=new Uint8Array(raw.length);
      for (let j=0;j<raw.length;j++) part[j]=raw.charCodeAt(j);
      chunks.push(part);
    }
    return new Blob(chunks,{type});
  }
  function save(blobOrUrl,name) {
    const a=element("a");
    const temp=typeof blobOrUrl!=="string";
    const src=temp?URL.createObjectURL(blobOrUrl):blobOrUrl;
    a.href=src;
    a.download=name.split("/").pop();
    (reader.open?reader:document.body).append(a);
    a.click();
    a.remove();
    if (temp) setTimeout(()=>URL.revokeObjectURL(src),60000);
  }
  function saveText(path) {
    const doc=docs()[path];
    if (!doc) return;
    if (doc.kind==="Archive") return download(path);
    save(new Blob([doc.text],{type:"text/plain;charset=utf-8"}),path);
  }
  // Browsers restrict the download attribute between two local files.
  // The unhosted folder edition already has a standalone movie next to it.
  if (location.protocol==="file:" && movie.hasAttribute("src")) {
    const button=by('[data-download="theory-builder.mp4"]');
    const localFilm=link(movie.src,"Open MP4 in new tab");
    localFilm.target="_blank";
    localFilm.rel="noopener";
    localFilm.prepend(svg("ne"));
    button.replaceWith(localFilm);
  }
  function download(name) {
    if (name==="theory-builder.mp4") {
      prepareMovie();
      save(movie.getAttribute("src"),name);
    } else if (name==="bird-and-frog.png") {
      save(id("plate").src,name);
    } else {
      const record=id("asset:"+name);
      if (!record) return notify("The requested download is missing.");
      const kind=name.endsWith(".zip")?"application/zip":name.endsWith(".png")?"image/png":
        name.endsWith(".vtt")?"text/vtt":"text/plain";
      save(base64Blob(record.textContent,kind),name);
    }
  }
  document.addEventListener("click",event=>{
    const action=event.target.closest("[data-download],[data-save-source],[data-copy]");
    if (!action) return;
    event.preventDefault();
    const d=action.dataset;
    if (d.copy) copy(id(d.copy).textContent.trim());
    else if (d.saveSource) saveText(d.saveSource);
    else download(d.download);
  });

  // Keyboard navigation and deep links for the three sets of reading tabs.
  if (!/Mac|iPhone|iPad/i.test(navigator.platform)) id("shortcut").textContent="Ctrl K";
  const menu=id("menu-button");
  function mobile(open) {
    menu.setAttribute("aria-expanded",String(open));
    id("nav").classList.toggle("open",open);
    by("use",menu).setAttribute("href",open?"#i-x":"#i-menu");
  }
  menu.addEventListener("click",()=>mobile(menu.getAttribute("aria-expanded")!=="true"));
  document.addEventListener("click",e=>{if (!menu.contains(e.target)) mobile(false)});
  const sections=all("#nav a").map(a=>[a,id(a.hash.slice(1))]);
  let pendingScroll=false;
  function navPosition() {
    pendingScroll=false;
    const pos=innerHeight*.27;
    const active=sections.filter(([,el])=>el.getBoundingClientRect().top<=pos).at(-1)?.[0];
    for (const [a] of sections) {
      if (a===active) a.setAttribute("aria-current","location");
      else a.removeAttribute("aria-current");
    }
  }
  window.addEventListener("scroll",()=>{
    if (!pendingScroll) {pendingScroll=true; requestAnimationFrame(navPosition)}
  },{passive:true});
  const tabRoutes = new Map();
  let tabFrame=0;
  function activate(tab, write=false) {
    const panel=id(tab.getAttribute("aria-controls"));
    const group=tab.closest("[data-tabs]");
    const tabs=all("[role=tab]",group);
    for (const t of tabs) {
      const isOn=t===tab;
      t.tabIndex=isOn?0:-1;
      t.setAttribute("aria-selected",String(isOn));
      id(t.getAttribute("aria-controls")).hidden=!isOn;
    }
    if (write) {
      // Only the last selection that will actually be painted needs a URL.
      // This also keeps key repeat from flooding the browser's history API.
      cancelAnimationFrame(tabFrame);
      const before=location.href;
      tabFrame=requestAnimationFrame(()=>{
        if (!reader.open && location.href===before && !panel.hidden)
          history.replaceState(history.state,"","#"+panel.id);
      });
    }
  }
  for (const group of all("[data-tabs]")) {
    const tabs=all("[role=tab]",group);
    for (const [i,tab] of tabs.entries()) {
      tabRoutes.set(tab.getAttribute("aria-controls"), tab);
      tab.addEventListener("click",()=>activate(tab,true));
      tab.addEventListener("keydown",event=>{
        let next;
        const key=event.key;
        if (key==="Home") next=0;
        else if (key==="End") next=tabs.length-1;
        else if (key==="ArrowRight"||key==="ArrowDown") next=(i+1)%tabs.length;
        else if (key==="ArrowLeft"||key==="ArrowUp") next=(i+tabs.length-1)%tabs.length;
        else return;
        event.preventDefault();
        tabs[next].focus({preventScroll:true});
        activate(tabs[next],true);
      });
    }
    activate(tabs[0]);
  }
  // The worker experiment uses the output of Probe.lean for every selection.
  function workerRule() {
    const w=id("worker").value,peer=id("peer").value;
    const result=model.observers[w][peer];
    id("decision").textContent=result.code;
    id("view").textContent=result.view;
    for (const k of ["wait","allow"]) {
      id(k).textContent=result[k]?"Yes":"No";
      id(k).className=result[k]?"positive":"negative";
    }
    const change=by("#flip-worker span");
    change.textContent=w==="running"?"Crash the running worker":w==="crashed"?"Run the worker again":"Try a running worker";
    id("worker-note").textContent=peer==="running"?
      "The peer is still running, so the waiting light stays on even if this worker crashes.":
      ["running","crashed"].includes(w)?"A crash leaves publication blocked and switches off the waiting light.":
      result.allow?"Every report is acceptable and there is a proof.":
      (w==="cancelled" && ["none","cancelled"].includes(peer))?"A cancellation alone does not supply a proof.":
      "At least one report blocks publication.";
  }
  for (const k of ["worker","peer"]) id(k).addEventListener("change",workerRule);
  id("flip-worker").addEventListener("click",()=>{
    id("worker").value=id("worker").value==="running"?"crashed":"running";
    workerRule();
  });
  workerRule();

  function squares(canvas,n,step,color) {
    const ctx=canvas.getContext("2d");
    if (!ctx) return;
    const cols=Math.floor(canvas.width/step);
    ctx.clearRect(0,0,canvas.width,canvas.height);
    ctx.fillStyle=color;
    for (let i=0;i<n;i++) ctx.fillRect((i%cols)*step,Math.floor(i/cols)*step,step-1,step-1);
  }
  function retryBudget() {
    const n=Number(id("workers-n").value), count=2**n;
    id("n-view").textContent=n;
    id("linear").textContent=fmt(n+1);
    id("exponential").textContent=fmt(count);
    let step=18;
    while (Math.floor(520/step)*Math.floor(160/step)<count) step--;
    squares(id("count-map"),n+1,step,"#1547ad");
    squares(id("set-map"),count,step,"#cf4d21");
  }
  id("workers-n").addEventListener("input",retryBudget);
  retryBudget();
  let replay=0;
  function retryTrace() {
    const controls=model.controls;
    for (const k of [0,1]) {
      const received=new Set([k,0,2].slice(0,replay+1));
      all("#retry-"+(k+1)+" span").forEach((el,j)=>{
        el.classList.toggle("arrived",received.has(j));
        el.setAttribute("aria-label",el.textContent+(received.has(j)?" replied":" still due"));
      });
      const publish=controls[k][replay+1];
      id("retry-out-"+(k+1)).textContent=publish?"Publish":(3-received.size)+" left";
    }
    by("#retry-next span").textContent=["Send Alice to both","Send Cora to both","Reset messages"][replay];
    id("retry-description").textContent=[
      "Struck-through names have replied. The same count hides who is missing.",
      "Alice’s message is a repeat in I and a new reply in II.",
      "History I still needs Ben. History II has a reply from everyone."][replay];
  }
  id("retry-next").addEventListener("click",()=>{replay=(replay+1)%3;retryTrace()});
  retryTrace();

  function bookings() {
    const value=Number(by('[name="price"]:checked').value);
    const [max,count]=model.rooms[value];
    id("b-value").textContent=value;
    id("booking-a").classList.toggle("optimum",max===1);
    id("booking-b").classList.toggle("optimum",max===value);
    id("booking-opt").textContent=max;
    id("booking-count").textContent=count;
    id("booking-note").textContent=["Only booking A is optimal.","Both offers tie. Choose one of them.","Only booking B is optimal."][value];
  }
  id("price-options").addEventListener("change",bookings);
  bookings();
  id("pad-choice").addEventListener("click",()=>{
    const padded=id("second-number").textContent==="4";
    id("second-number").textContent=padded?"04":"4";
    by("#pad-choice span").textContent=padded?"Remove the leading zero":"Add a leading zero";
    id("incumbent").textContent=padded?"Only entry 1 is shortest. The same first choice now rules out entry 2.":
      "Both are shortest. Keeping only entry 1 hides a valid alternative.";
  });

  // Both the standalone HTML and the folder edition use a real video element.
  // Local Blob URLs keep file:// caption tracks and seeking independent of a server.
  const transcript=id("script-body");
  transcript.hidden=true;
  const lines=all(".spoken");
  const chapters=all(".chapter");
  const band=id("caption-band");
  let prepared=false,english=null,currentChapter=-1,currentLine=-1;
  let separateCC=false;
  const fullscreen=()=>!!(document.fullscreenElement||document.webkitFullscreenElement||movie.webkitDisplayingFullscreen);
  function drawCaption() {
    if (!band.hidden) band.textContent=english?.activeCues?.[0]?.text||"";
  }
  function refreshCaptionButton() {
    // Let an explicit choice in the browser's own captions menu take precedence.
    if (english?.mode==="showing"&&!fullscreen()) separateCC=false;
    if (english?.mode==="disabled") separateCC=false;
    const visible=separateCC||english?.mode==="showing";
    band.hidden=!separateCC||fullscreen();
    drawCaption();
    id("toggle-cc").setAttribute("aria-pressed",String(visible));
    id("cc-action").textContent=visible?"Hide captions":"Show captions";
  }
  function fullscreenCaptions() {
    if (!separateCC || !english) return;
    english.mode=fullscreen()?"showing":"hidden";
    refreshCaptionButton();
  }
  for (const event of ["fullscreenchange","webkitfullscreenchange"]) document.addEventListener(event,fullscreenCaptions);
  for (const event of ["webkitbeginfullscreen","webkitendfullscreen"]) movie.addEventListener(event,fullscreenCaptions);
  function prepareMovie() {
    if (prepared) return;
    if (!movie.hasAttribute("src")) {
      const file=id("asset:theory-builder.mp4");
      if (!file) return;
      const blob=base64Blob(file.textContent,"video/mp4");
      movie.src=URL.createObjectURL(blob);
      file.remove();
    }
    const tr=element("track");
    tr.kind="captions";
    tr.label="English";
    tr.srclang="en";
    tr.src=URL.createObjectURL(new Blob([model.captions],{type:"text/vtt;charset=utf-8"}));
    tr.addEventListener("error",()=>notify("Captions could not load. The full transcript is below the film."));
    movie.append(tr);
    english=tr.track;
    english.addEventListener("cuechange",drawCaption);
    if (english.mode!=="showing") english.mode="hidden";
    movie.textTracks.addEventListener("change",refreshCaptionButton);
    movie.preload="metadata";
    prepared=true;
    refreshCaptionButton();
  }
  function synchronize() {
    const t=movie.currentTime;
    // Media elements round seeks to microseconds. Compare the nearest frame
    // on the same 30 Hz clock as the chapter metadata.
    const instant=Math.round(t*30);
    const c=chapters.findIndex(ch=>instant>=Math.round(Number(ch.dataset.seek)*30)&&instant<Math.round(Number(ch.dataset.end)*30));
    if (c!==currentChapter) {
      chapters.forEach((ch,i)=>{if (i===c) ch.setAttribute("aria-current","true");else ch.removeAttribute("aria-current")});
      currentChapter=c;
    }
    if (!transcript.hidden) {
      const idx=lines.findLastIndex(row=>Number(by("button",row).dataset.seek)<=t+.025);
      if (idx!==currentLine) {
        lines.forEach((node,i)=>node.classList.toggle("playing",i===idx));
        currentLine=idx;
      }
    }
  }
  function filmFocus() {
    const screen=by(".watch-panel");
    const box=screen.getBoundingClientRect();
    const enoughSpace=innerHeight>screen.clientHeight+350;
    if (enoughSpace) id("film").scrollIntoView({block:"start"});
    else if (box.top<78 || box.bottom>innerHeight-12) screen.scrollIntoView({block:"center"});
  }
  function play(at) {
    prepareMovie();
    if (typeof at==="number") movie.currentTime=at;
    const pending=movie.play();
    if (pending) pending.catch(e=>{
      if (e.name!=="AbortError") notify("Press Play in the video to start playback.");
    });
    synchronize();
  }
  all("[data-seek]").forEach(b=>b.addEventListener("click",()=>{
    play(Number(b.dataset.seek));
    filmFocus();
  }));
  id("play-cover").addEventListener("click",()=>play());
  movie.addEventListener("play",()=>{id("play-cover").hidden=true;synchronize()});
  movie.addEventListener("timeupdate",synchronize);
  movie.addEventListener("seeked",synchronize);
  movie.addEventListener("ended",()=>{id("play-cover").hidden=false});
  by("[data-watch]").addEventListener("click",e=>{
    e.preventDefault();
    history.replaceState(null,"","#film");
    filmFocus();
    play();
  });
  id("script-toggle").addEventListener("click",event=>{
    transcript.hidden=!transcript.hidden;
    event.currentTarget.setAttribute("aria-expanded",String(!transcript.hidden));
    by("span",event.currentTarget).textContent=transcript.hidden?"Read transcript":"Hide transcript";
    synchronize();
  });
  id("toggle-cc").addEventListener("click",()=>{
    prepareMovie();
    if (!english) return;
    separateCC=!separateCC&&english.mode!=="showing";
    english.mode=separateCC&&fullscreen()?"showing":"hidden";
    refreshCaptionButton();
  });
  window.addEventListener("DOMContentLoaded",prepareMovie,{once:true});

  // Search titles, paths and complete source text locally. Strip accents for lookup
  // so, for example, Godel finds the notebook study without changing its spelling.
  const normalize=s=>s.normalize("NFD").replace(/\p{M}/gu,"").toLowerCase();
  const promoted=[
    "REPORT.md","README.md","skills/theory-builder/SKILL.md","evals/README.md",
    "experiments/portfolio/README.md","evidence/README.md",
    "research/von-neumann.md","research/von-neumann-witnesses.md","research/jacobi.md",
    "research/godel-process.md","research/hairer-process.md","research/wigderson-process.md",
    "formal/TheoryLab/Publication.lean","skills/README.md","docs/research-brief.md"];
  function priority(path) {
    const index=promoted.indexOf(path);
    if (index>=0) return index;
    return path.endsWith(".md")?23:path.endsWith(".lean")?26:30;
  }
  let corpus=null;
  function index() {
    if (!corpus) {
      corpus=Object.values(docs()).map(d=>({
        doc:d, title:normalize(d.title), path:normalize(d.path),
        body:normalize(d.text??d.contents.join(" ")), priority:priority(d.path),
      }));
      corpus.sort((a,b)=>a.priority-b.priority||a.path.localeCompare(b.path,"en"));
    }
    return corpus;
  }
  const query=id("query"),collection=id("library-kind"),type=id("library-type");
  let scope="",docLimit=35;
  function sliceHit(row,need) {
    const at=row.body.indexOf(need);
    if (at<0 || !row.doc.text) return null;
    const start=Math.max(0,at-52), stop=Math.min(row.doc.text.length,at+need.length+95);
    const p=element("p");
    p.append((start?"…":"")+row.doc.text.slice(start,at),element("mark","",row.doc.text.slice(at,at+need.length)),
      row.doc.text.slice(at+need.length,stop)+(stop<row.doc.text.length?"…":""));
    return p;
  }
  function search(reset=true) {
    if (reset) docLimit=35;
    const term=normalize(query.value.trim());
    const pieces=term.split(/\s+/).filter(Boolean).slice(0,10);
    const hits=[];
    for (const row of index()) {
      const d=row.doc;
      if ((scope && !d.path.startsWith(scope)) || (type.value && d.kind!==type.value) ||
          (collection.value && d.category!==collection.value)) continue;
      if (!pieces.every(s=>row.body.includes(s)||row.title.includes(s)||row.path.includes(s))) continue;
      let rank=0;
      if (term) {
        rank=Number(row.body.includes(term))+4*Number(row.path.includes(term))+
             7*Number(row.title.includes(term))+12*Number(row.path.endsWith("/"+term));
        rank+=pieces.reduce((v,s)=>v+Number(row.title.includes(s))+Number(row.path.includes(s)),0);
      }
      hits.push({row,rank});
    }
    hits.sort((a,b)=>b.rank-a.rank);
    const dest=id("results");
    dest.replaceChildren();
    for (const {row} of hits.slice(0,docLimit)) {
      const d=row.doc;
      const a=link("#doc/"+d.path,"","hit");
      const heading=element("h3","",d.title);
      heading.append(svg("ne"));
      a.append(heading,element("span","path",d.path+"  ·  "+d.kind+"  ·  "+kb(d.size)));
      if (term) {
        const match=sliceHit(row,row.body.includes(term)?term:pieces.find(k=>row.body.includes(k))||term);
        if (match) a.append(match);
      }
      dest.append(a);
    }
    if (!hits.length) dest.append(element("p","empty","No matching files. Try a shorter search or clear the filters."));
    id("results-count").textContent=fmt(hits.length)+" file"+(hits.length===1?"":"s")+(scope?" in "+scope:"");
    id("more-docs").hidden=hits.length<=docLimit;
  }
  [query,collection,type].forEach(input=>input.addEventListener("input",()=>search()));
  query.addEventListener("keydown",event=>{
    if (event.key==="Enter") by("#results a")?.click();
    if (event.key==="ArrowDown") {event.preventDefault();by("#results a")?.focus()}
  });
  id("more-docs").addEventListener("click",()=>{docLimit+=50; search(false)});
  id("reset-search").addEventListener("click",()=>{
    if (scope) return navigate("#library");
    query.value=collection.value=type.value="";
    query.focus();
    search();
  });
  // The reader is hash-addressable and keeps the previous search and scroll
  // position in the history entry. Escape closes the entire reading session.
  let currentDoc=null,raw=false,paperHash="";
  const overlayAddress=hash=>/^#(?:library$|doc\/|files\/)/.test(hash);
  function trail(node,path) {
    node.replaceChildren();
    const parts=path.split("/");
    for (let i=0;i<parts.length-1;i++) {
      const prefix=parts.slice(0,i+1).join("/")+"/";
      node.append(link("#files/"+prefix,parts[i],"folder-link")," / ");
    }
    node.append(parts.at(-1));
  }
  function showSource(doc) {
    const pre=element("pre","source"+(doc.kind==="Article"||doc.kind==="Text"||doc.kind==="Log"?" wrap-source":""));
    pre.append(element("code","",doc.text));
    return pre;
  }
  function renderBody() {
    const doc=currentDoc;
    const article=id("paper-text");
    article.replaceChildren();
    if (doc.kind==="Archive") {
      const button=element("button","small-action","Download "+doc.title);
      button.type="button";
      button.dataset.download=doc.path;
      article.append(element("h1","",doc.title),
          element("p","",fmt(doc.contents.length)+" archive entries · "+kb(doc.size)),button);
      const names=element("div","archive-files");
      for (const f of doc.contents) names.append(element("div","",f));
      article.append(names);
    } else if (raw||!doc.html) {
      article.append(element("h1","",doc.title),showSource(doc));
    } else {
      if (doc.kind==="Lean") article.append(element("h1","",doc.title));
      // Markup here is generated at build time with raw Markdown HTML disabled.
      article.insertAdjacentHTML("beforeend",doc.html);
      for (const img of all("img[data-image]",article)) {
        const name=img.dataset.image;
        img.src=name==="bird-and-frog.png"?id("plate").src:
          "data:image/png;base64,"+id("asset:"+name).textContent.replace(/\s+/g,"");
      }
      if (doc.front) article.append(element("aside","meta-note",doc.front));
    }
    id("article-raw").hidden=!doc.html;
    id("article-copy").hidden=doc.kind==="Archive";
    by("span",id("article-raw")).textContent=raw?"Read":"Source";
    all("pre",article).forEach(n=>{n.tabIndex=0});
    const nav=id("paper-contents");
    nav.replaceChildren();
    if (doc.toc.length>1&&!raw) {
      nav.append(element("h3","","In this document"));
      const select=element("select","contents-picker");
      select.setAttribute("aria-label","Jump to a heading");
      select.add(new Option("In this document…",""));
      for (const [level,text,slug] of doc.toc) {
        if (level>3) continue;
        const href="#doc/"+doc.path+"::"+slug;
        nav.append(link(href,text,level>=3?"sub":""));
        select.add(new Option(text,href));
      }
      select.addEventListener("change",()=>{if (select.value) navigate(select.value)});
      nav.append(select);
    }
  }
  function positionPaper(anchor,restore) {
    if (typeof restore==="number") {
      readerScroll.scrollTop=restore;
      return;
    }
    const headings=all("[id]",id("paper-text"));
    const target=anchor&&headings.find(h=>h.id===anchor);
    if (target) {
      const top=target.getBoundingClientRect().top-readerScroll.getBoundingClientRect().top;
      readerScroll.scrollTop+=top-23;
    } else readerScroll.scrollTop=0;
    for (const a of all("#paper-contents a")) {
      if (a.getAttribute("href")===paperHash) a.setAttribute("aria-current","location");
      else a.removeAttribute("aria-current");
    }
    const picker=by("#paper-contents select");
    if (picker) picker.value=anchor?paperHash:"";
  }
  function read(path,anchor,state) {
    const doc=docs()[path];
    if (!doc) {
      id("reader-title").textContent="File unavailable";
      id("paper-path").textContent=path;
      id("paper-text").replaceChildren(element("p","","This file is not in this edition."),link("#library","Open the library"));
      id("paper-contents").replaceChildren();
      id("related").replaceChildren();
      currentDoc=null;
      return;
    }
    currentDoc=doc;
    paperHash="#doc/"+path+(anchor?"::"+anchor:"");
    raw=!!state.raw;
    id("reader-title").textContent=doc.title;
    trail(id("paper-path"),doc.path);
    renderBody();
    const related=id("related");
    related.replaceChildren();
    const parent=path.substring(0,path.lastIndexOf("/")+1);
    const more=Object.values(docs()).filter(d=>d.path!==path &&
      d.path.substring(0,d.path.lastIndexOf("/")+1)===parent);
    if (more.length) {
      related.append(element("h3","","In the same folder"));
      for (const d of more.slice(0,7)) related.append(link("#doc/"+d.path,d.path.split("/").pop(),""));
      if (more.length>7) related.append(link("#files/"+parent,"View folder →",""));
    }
    positionPaper(anchor,state.scroll);
  }

  id("article-raw").addEventListener("click",()=>{
    if (!currentDoc) return;
    raw=!raw;
    renderBody();
    readerScroll.scrollTop=0;
  });
  id("article-copy").addEventListener("click",()=>currentDoc&&copy(currentDoc.text));
  id("article-save").addEventListener("click",()=>currentDoc&&saveText(currentDoc.path));
  id("reader-top").addEventListener("click",()=>{readerScroll.scrollTop=0;readerScroll.focus({preventScroll:true})});
  function routeHash() {
    try {return decodeURIComponent(location.hash)} catch {return location.hash}
  }
  let returnTo=null;
  let lastRoute=null;
  function paintReader(addr,state) {
    if (!reader.open) {
      returnTo=document.activeElement;
      document.body.classList.add("locked");
      movie.pause();
      reader.showModal();
    }
    const reading=addr.startsWith("#doc/");
    id("read-paper").hidden=!reading;
    id("catalog").hidden=reading;
    id("reader-search").hidden=!(reading);
    id("reader-back").disabled=!state.depth && !reading && !addr.startsWith("#files/");
    id("reader-back").setAttribute("aria-label",state.depth>1?"Previous library view":"Return to the study");
    readerScroll.scrollTop=0;
    readerScroll.focus({preventScroll:true});
    if (reading) {
      const [path,anchor]=addr.slice(5).split("::");
      read(path,anchor,state);
    } else {
      scope=addr.startsWith("#files/")?addr.slice(7):"";
      id("reader-title").textContent=scope||"All documents";
      id("catalog-title").textContent=scope||"Study library";
      [query,collection,type].forEach((el,i)=>el.value=state.filters?.[i]||"");
      docLimit=state.limit||35;
      search(false);
      readerScroll.scrollTop=state.scroll||0;
      if (!state.scroll) query.focus({preventScroll:true});
    }
  }
  function remember() {
    const addr=routeHash();
    if (!overlayAddress(addr)) return;
    const memo={...history.state,scroll:readerScroll.scrollTop};
    if (addr.startsWith("#doc/")) memo.raw=raw;
    else {
      memo.filters=[query,collection,type].map(i=>i.value);
      memo.limit=docLimit;
    }
    history.replaceState(memo,"");
  }
  function closeReader() {
    if (reader.open) {
      reader.close();
      document.body.classList.remove("locked");
      returnTo?.focus({preventScroll:true});
      returnTo=null;
      currentDoc=null;
    }
  }
  function dismiss() {
    const n=history.state?.depth||0;
    if (n>0) history.go(-n);
    else {
      history.replaceState(null,"",location.pathname+location.search);
      closeReader();
      lastRoute=null;
    }
  }
  function applyRoute() {
    const hash=routeHash(),state=history.state||{};
    if (hash===lastRoute && reader.open) return;
    lastRoute=hash;
    if (overlayAddress(hash)) return paintReader(hash,state);
    const wasOpen=reader.open;
    closeReader();
    const dest=hash.slice(1);
    if (tabRoutes.has(dest)) {
      const tab=tabRoutes.get(dest);
      activate(tab);
      if (!wasOpen) tab.closest(".switcher").scrollIntoView({block:"start"});
    } else if (dest==="methods") {
      by("#methods details").open=true;
      if (!wasOpen) id("methods").scrollIntoView({block:"start"});
    } else if (dest.startsWith("task-") && id(dest)) {
      id(dest).open=true;
    }
  }
  function navigate(hash) {
    if (hash===routeHash()&&reader.open) {
      readerScroll.scrollTop=0;
      if (hash==="#library") query.focus();
      return;
    }
    remember();
    const depth=reader.open?(history.state?.depth||0)+1:1;
    history.pushState({depth},"",hash);
    lastRoute=null;
    applyRoute();
  }
  document.addEventListener("click",event=>{
    if (event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button!==0) return;
    const a=event.target.closest('a[href^="#"]');
    if (!a) return;
    const target=a.getAttribute("href");
    if (overlayAddress(target)) {
      event.preventDefault();
      navigate(target);
    } else if (target==="#methods") by("#methods details").open=true;
  });
  reader.addEventListener("cancel",e=>{e.preventDefault();dismiss()});
  reader.addEventListener("click",e=>{if(e.target===reader)dismiss()});
  id("reader-dismiss").addEventListener("click",dismiss);
  id("reader-back").addEventListener("click",()=>{
    if (history.state?.depth) history.back();
    else navigate("#library");
  });
  id("reader-search").addEventListener("click",()=>navigate("#library"));
  document.addEventListener("keydown",event=>{
    if ((event.ctrlKey||event.metaKey)&&event.key.toLowerCase()==="k") {
      event.preventDefault();
      navigate("#library");
    }
    if (event.key==="Escape"&&!event.isComposing) {
      if (reader.open) {
        // A nonempty <input type=search> otherwise consumes the first Escape.
        event.preventDefault();
        dismiss();
      } else mobile(false);
    }
  });
  window.addEventListener("popstate",applyRoute);
  window.addEventListener("hashchange",applyRoute);
  document.documentElement.classList.add("ready");
  applyRoute();
  navPosition();
})();
