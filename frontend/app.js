const $=id=>document.getElementById(id);
const API_LIST=[
{id:"weather",name:"Open-Meteo Weather",category:"Other",desc:"Current weather by coordinates.",path:"weather",free:true},
{id:"currency",name:"Frankfurter",category:"Other",desc:"Latest reference exchange rates.",path:"currency",free:true},
{id:"ip",name:"ipify Public IP",category:"Other",desc:"Get the backend server's outbound IP.",path:"ip",free:true},
{id:"books",name:"Open Library",category:"Other",desc:"Search books and authors.",path:"books",free:true},
{id:"github",name:"GitHub",category:"Other",desc:"Look up public GitHub profiles.",path:"github",free:true},
{id:"youtube",name:"YouTube",category:"Social",desc:"Search public videos using YouTube Data API.",path:"youtube"},
{id:"instagram",name:"Instagram Graph API",category:"Social",desc:"Read an authorized professional account profile.",path:"instagram"},
{id:"facebook",name:"Facebook Graph API",category:"Social",desc:"Read the authorized account profile.",path:"facebook"},
{id:"tiktok",name:"TikTok",category:"Social",desc:"Read authorized user profile fields.",path:"tiktok"},
{id:"reddit",name:"Reddit",category:"Social",desc:"Search Reddit via OAuth.",path:"reddit"},
{id:"x",name:"X",category:"Social",desc:"Search recent public posts.",path:"x"},
{id:"discord",name:"Discord",category:"Social",desc:"Read the configured bot identity.",path:"discord"},
{id:"telegram",name:"Telegram",category:"Social",desc:"Read the configured bot identity.",path:"telegram"},
{id:"gemini",name:"Gemini",category:"AI",desc:"Generate text with Google's Gemini API.",path:"gemini"},
{id:"openai",name:"OpenAI",category:"AI",desc:"Generate text with the OpenAI Responses API.",path:"openai"},
{id:"huggingface",name:"Hugging Face",category:"AI",desc:"Run inference on a selected hosted model.",path:"huggingface"},
{id:"virustotal",name:"VirusTotal",category:"Cybersecurity",desc:"Retrieve an existing URL analysis report.",path:"virustotal"},
{id:"abuseipdb",name:"AbuseIPDB",category:"Cybersecurity",desc:"Check IP reputation.",path:"abuseipdb"},
{id:"shodan",name:"Shodan",category:"Cybersecurity",desc:"Look up public host information.",path:"shodan"},
{id:"nvd",name:"NVD CVE Database",category:"Cybersecurity",desc:"Search NIST's public vulnerability database.",path:"nvd",free:true},
{id:"spotify",name:"Spotify",category:"Other",desc:"Search tracks, albums, artists or playlists.",path:"spotify"},
{id:"news",name:"NewsAPI",category:"Other",desc:"Search current news articles.",path:"news"},
{id:"rawg",name:"RAWG Games",category:"Other",desc:"Search video game metadata.",path:"rawg"}
];
let base=localStorage.getItem("apiBase")||window.location.origin,category="All";
$("base").value=base;
function show(data){$("result").textContent=typeof data==="string"?data:JSON.stringify(data,null,2)}
async function request(path,options={}){show("Loading…");try{const r=await fetch(base+path,options);let data;try{data=await r.json()}catch{data={error:"The server returned a non-JSON response."}}if(!r.ok)throw new Error(data.detail||data.error||"Request failed");show(data);return data}catch(e){show({error:e.message,tip:"Check backend URL, server status and provider credentials."});return null}}
function renderCards(){const q=$("search").value.trim().toLowerCase();const items=API_LIST.filter(x=>(category==="All"||x.category===category)&&(!q||(x.name+" "+x.desc+" "+x.category).toLowerCase().includes(q)));$("apiGrid").innerHTML=items.map(x=>'<article class="api-card"><div class="card-top"><span class="category">'+x.category+'</span><span class="key-tag">'+(x.free?"No key":"Credentials")+'</span></div><h3>'+x.name+'</h3><p>'+x.desc+'</p><button data-pick="'+x.id+'">Open in playground →</button></article>').join("")||'<div class="panel muted">No APIs match your search.</div>';document.querySelectorAll("[data-pick]").forEach(b=>b.addEventListener("click",()=>{$("playApi").value=b.dataset.pick;syncPlay();$("playground")?.scrollIntoView({behavior:"smooth"});$("playInput").focus()}))}
function renderSelect(){$("playApi").innerHTML=API_LIST.map(x=>'<option value="'+x.id+'">'+x.category+" · "+x.name+'</option>').join("");syncPlay()}
function syncPlay(){const id=$("playApi").value;$("promptWrap").classList.toggle("hidden",!["gemini","openai","huggingface"].includes(id));$("playInput").placeholder=({weather:"latitude,longitude e.g. 25.5941,85.1376",currency:"BASE,SYMBOL e.g. USD,INR",ip:"No input needed",books:"Book search term",github:"GitHub username",youtube:"Video search term",instagram:"No input needed",facebook:"No input needed",tiktok:"No input needed",reddit:"Reddit search term",x:"Recent post search term",discord:"No input needed",telegram:"No input needed",virustotal:"Full URL e.g. https://example.com",abuseipdb:"IP address",shodan:"Public IP address",nvd:"CVE keyword e.g. OpenSSL",spotify:"Track / artist search term",news:"News search term",rawg:"Game search term"})[id]||"Enter input";$("playInput").disabled=["ip","instagram","facebook","tiktok","discord","telegram"].includes(id)}
function encoded(v){return encodeURIComponent(v.trim())}
async function runPlay(){const id=$("playApi").value,v=$("playInput").value.trim();let path="",options={};switch(id){
case"weather":{const [lat,lon]=v.split(",").map(Number);if(!Number.isFinite(lat)||!Number.isFinite(lon))return show("Enter latitude,longitude (example: 25.5941,85.1376).");path="/api/weather?latitude="+lat+"&longitude="+lon;break}
case"currency":{const [a,b]=v.split(",");path="/api/currency?base="+encoded(a||"USD")+"&symbols="+encoded(b||"INR");break}
case"ip":path="/api/ip";break;case"books":path="/api/books?q="+encoded(v);break;case"github":path="/api/github/user/"+encoded(v);break;
case"youtube":path="/api/youtube/search?q="+encoded(v);break;case"instagram":path="/api/instagram/me";break;case"facebook":path="/api/facebook/me";break;case"tiktok":path="/api/tiktok/me";break;case"reddit":path="/api/reddit/search?q="+encoded(v);break;case"x":path="/api/x/search?q="+encoded(v);break;case"discord":path="/api/discord/me";break;case"telegram":path="/api/telegram/me";break;
case"gemini":case"openai":case"huggingface":path=id==="gemini"?"/api/ai/generate":id==="openai"?"/api/ai/openai":"/api/ai/huggingface?model="+encoded(v||"google/flan-t5-base");options={method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({prompt:$("playPrompt").value})};break;
case"virustotal":path="/api/security/virustotal/url?url="+encoded(v);break;case"abuseipdb":path="/api/security/abuseipdb/check?ip="+encoded(v);break;case"shodan":path="/api/security/shodan/host/"+encoded(v);break;case"nvd":path="/api/security/nvd/cves?keyword="+encoded(v);break;case"spotify":path="/api/spotify/search?q="+encoded(v);break;case"news":path="/api/news?q="+encoded(v);break;case"rawg":path="/api/games/search?q="+encoded(v);break;default:return show("This API is not available in the playground yet.");}
request(path,options)}
async function refreshStatus(){const data=await request("/api/status");if(!data||!data.providers)return;const labels={ready:"No key needed",configured:"Configured",needs_credentials:"Needs credentials",configured_check_permissions:"Check permissions"};$("statusGrid").innerHTML=data.providers.map(p=>'<article class="status-card"><div><strong>'+p.name+'</strong><span class="status '+p.status+'">'+(labels[p.status]||p.status)+'</span></div><small>'+p.category+' · '+p.message+'</small></article>').join("")}
$("save").addEventListener("click",()=>{base=$("base").value.trim().replace(/\/$/,"");localStorage.setItem("apiBase",base);$("connection").textContent="Connected target: "+base;refreshStatus()});
$("refreshStatus").addEventListener("click",refreshStatus);$("clear").addEventListener("click",()=>show("Response cleared."));$("search").addEventListener("input",renderCards);$("playApi").addEventListener("change",syncPlay);$("runPlay").addEventListener("click",runPlay);
document.querySelectorAll("[data-category]").forEach(b=>b.addEventListener("click",()=>{category=b.dataset.category;document.querySelectorAll(".filter").forEach(x=>x.classList.toggle("active",x===b));renderCards()}));
renderCards();renderSelect();refreshStatus();