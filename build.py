"""Builds jobcard_component/index.html from the MVP page and adds the Streamlit <-> Python bridge.
Run:  python build.py [path/to/mvp/index.html]
"""
import sys, pathlib
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "../mvp/index.html")
out = pathlib.Path(__file__).parent / "index.html"
BRIDGE = r"""<script>
/* Streamlit bridge: the page asks Python (server side) to call Groq. The API key never reaches the browser. */
(function(){
  var pending={},n=0,H=940;
  function post(type,data){window.parent.postMessage(Object.assign({isStreamlitMessage:true,type:type},data||{}),'*')}
  window.addEventListener('message',function(e){
    var d=e.data;if(!d||d.type!=='streamlit:render')return;
    var r=(d.args||{}).ai_result;
    if(r&&pending[r.id]){var p=pending[r.id];delete pending[r.id];
      if(r.error)p.rej(new Error(r.error));else p.res({text:r.text})}
  });
  function sample(prompt){
    return new Promise(function(res,rej){
      var id='r'+(++n)+'_'+Date.now();pending[id]={res:res,rej:rej};
      post('streamlit:setComponentValue',{value:{id:id,prompt:prompt},dataType:'json'});
    });
  }
  window.claude={use:function(n){return n==='dictation'?Promise.reject(new Error('no dictation')):Promise.resolve(sample)}};
  window.JC_STREAMLIT=true;
  /* Fit the frame to the visible browser window so only the app scrolls, not the whole page. */
  function fit(){
    var h=H;
    try{h=Math.max(520,Math.floor(window.parent.innerHeight-24))}catch(e){}
    if(h!==fit.last){fit.last=h;post('streamlit:setFrameHeight',{height:h})}
  }
  post('streamlit:componentReady',{apiVersion:1});
  fit();
  try{window.parent.addEventListener('resize',fit)}catch(e){}
  window.addEventListener('resize',fit);
  setTimeout(fit,500);
})();
</script>
"""
html = src.read_text(encoding="utf-8")
assert "<head>" in html, "no <head> tag found"
html = html.replace("<head>", "<head>\n" + BRIDGE, 1)
old = "AI will read your message and fill in what you already said."
assert old in html, "status text changed"
html = html.replace(old, old + " Your message is sent to an AI service (Groq) to be read, so please do not type personal details.", 1)
out.write_text(html, encoding="utf-8")
print("wrote", out, len(html), "bytes")
