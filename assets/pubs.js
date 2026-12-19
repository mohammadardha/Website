(function(){
  var q=document.getElementById('q'), f=document.getElementById('f'), t=document.getElementById('t');
  var items=[].slice.call(document.querySelectorAll('.pub')), out=document.getElementById('count');
  if(!q || !f || !t || !out) return;
  function apply(){
    var term=q.value.trim().toLowerCase(), type=f.value, topic=t.value, shown=0;
    items.forEach(function(el){
      var okTerm = !term || el.dataset.q.indexOf(term)>-1;
      var okType = type==='all' || el.dataset.type===type;
      var okTopic = topic==='all' || el.dataset.t.indexOf(topic)>-1;
      var show = okTerm && okType && okTopic;
      el.classList.toggle('hide', !show);
      if(show) shown++;
    });
    out.textContent = shown + (shown===1?' publication':' publications') + ' shown';
  }
  q.addEventListener('input', apply); f.addEventListener('change', apply); t.addEventListener('change', apply);
  apply();
})();
