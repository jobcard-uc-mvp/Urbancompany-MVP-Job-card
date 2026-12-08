"""Builds web.html (GitHub Pages) from the MVP page. The page calls a small Cloudflare Worker that holds the Groq key.
Run:  python build_web.py [path/to/mvp/index.html]
"""
import sys, pathlib
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "../mvp/index.html")
out = pathlib.Path(__file__).parent / "web.html"
WORKER = "https://holy-sky-1eaa.jobcard-uc-mvp.workers.dev/"
BRIDGE = """<script>
/* Web bridge: the page asks a small proxy (Cloudflare Worker) to call Groq. The API key never reaches the browser. */
(function(){
  var calls=0;
  function sample(prompt){
    if(++calls>25)return Promise.reject(new Error('session limit'));
    var ctl=new AbortController(),t=setTimeout(function(){ctl.abort()},20000);
    return fetch('%s',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({prompt:String(prompt).slice(0,9000)}),signal:ctl.signal})
      .then(function(r){clearTimeout(t);return r.json().then(function(d){if(!r.ok||d.error||!d.text)throw new Error(d.error||('HTTP '+r.status));return {text:d.text}})})
      .catch(function(e){clearTimeout(t);throw e});
  }
  window.claude={use:function(n){return n==='dictation'?Promise.reject(new Error('no dictation')):Promise.resolve(sample)}};
})();
</script>
""" % WORKER
html = src.read_text(encoding="utf-8")
assert "<head>" in html, "no <head> tag found"
html = html.replace("<head>", "<head>\n" + BRIDGE, 1)
old = "AI will read your message and fill in what you already said."
assert old in html, "status text changed"
html = html.replace(old, old + " Your message is sent to an AI service (Groq) to be read, so please do not type personal details.", 1)

out.write_text(html, encoding="utf-8")
print("wrote", out, len(html), "bytes")
