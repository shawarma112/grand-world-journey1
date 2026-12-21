const DATA_URL = "data.json";
const labels = {
 hotels:"Hotels",halal_restaurants:"Halal restaurants",attractions:"Attractions",
 activities:"Experiences & activities",intercity_transport:"Intercity transport",
 international_flights:"International flights",budget:"Budget research"
};
const pretty = s => (s || "unverified").replaceAll("_"," ");
const esc = s => String(s ?? "").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

fetch(DATA_URL).then(r=>r.json()).then(data=>{
 const destinations=data.destinations;
 const grid=document.getElementById("destination-grid");
 grid.innerHTML=destinations.map((d,i)=>`
 <article class="destination-card">
 <span class="emoji">${d.emoji}</span><span class="nights">${d.nights} NIGHTS</span>
 <h3>${esc(d.name)}</h3><p>${esc(d.country)} &middot; ${esc(d.dates)}</p>
 </article>`).join("");

 const city=document.getElementById("city-filter");
 destinations.forEach(d=>city.add(new Option(d.name,d.name)));
 const search=document.getElementById("search");
 const category=document.getElementById("category-filter");
 const status=document.getElementById("status-filter");
 const results=document.getElementById("research-grid");

 function render(){
   const q=search.value.toLowerCase().trim();
   const filtered=data.items.filter(x=>
     (!city.value || x.destination===city.value) &&
     (!category.value || x.category===category.value) &&
     (!status.value || x.verification_status===status.value) &&
     (!q || [x.title,x.description,x.destination,x.category,x.verification_notes].join(" ").toLowerCase().includes(q))
   );
   document.getElementById("result-count").textContent=`${filtered.length} OF ${data.items.length} RESEARCH RESULTS`;
   document.getElementById("no-results").hidden=filtered.length!==0;
   results.innerHTML=filtered.map(x=>{
     const validUrl=typeof x.url==="string" && /^https?:\/\//i.test(x.url);
     const price=x.price!==null && x.price!=="" ? `${esc(x.currency||"")} ${esc(x.price)}` : "No confirmed price";
     const desc=x.description || x.verification_notes || "Open the original source for further details. Date-specific availability and pricing have not been confirmed.";
     return `<article class="research-card">
       <div class="card-top"><h3>${esc(x.title||"Untitled result")}</h3>
       <span class="status ${esc(x.verification_status)}">${esc(pretty(x.verification_status))}</span></div>
       <p class="card-description">${esc(desc).slice(0,430)}</p>
       <div class="card-bottom"><span class="card-meta">${esc(x.destination)} &middot; ${esc(labels[x.category]||x.category)}<br>${price}</span>
       ${validUrl?`<a class="card-link" href="${esc(x.url)}" target="_blank" rel="noopener noreferrer">VIEW SOURCE &rarr;</a>`:"<span class='card-meta'>SOURCE LINK UNAVAILABLE</span>"}</div>
     </article>`;
   }).join("");
 }
 [search,city,category,status].forEach(el=>el.addEventListener("input",render));
 render();
}).catch(err=>{
 document.getElementById("research-grid").textContent="Unable to load the saved research data. Check that data.json is in the website folder.";
 console.error(err);
});