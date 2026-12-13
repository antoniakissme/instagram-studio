"""Two real Chromium tabs using Playwright's local fixture routing. No model/CDN required."""
import json, pathlib, mimetypes
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
url='https://studio-test.example/?test=1'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 c=b.new_context()
 def route(r):
  from urllib.parse import urlparse
  name=urlparse(r.request.url).path.lstrip('/') or 'index.html'
  f=root/name
  if f.is_file():r.fulfill(status=200,body=f.read_bytes(),content_type=mimetypes.guess_type(str(f))[0] or 'text/plain')
  else:r.abort()
 c.route('https://studio-test.example/**',route)
 c.route('https://cdn.jsdelivr.net/**',lambda r:r.abort())
 a=c.new_page();d=c.new_page()
 for t in [a,d]:t.goto(url,wait_until='domcontentloaded');t.wait_for_function('!!window.studio')
 a.wait_for_function('studio.isOwner()');assert not d.evaluate('studio.isOwner()')
 job=d.evaluate("studio.enqueue([{role:'mira',brief:'Single brief'}],{})")[0];id=job['id']
 a.wait_for_function("async id=>(await studio.list()).some(j=>j.id===id&&j.phase==='loading')",arg=id)
 a.wait_for_function("async id=>(await studio.list()).some(j=>j.id===id&&j.state==='done')",arg=id)
 jobs=d.evaluate('studio.list()');assert len(jobs)==1 and jobs[0]['attempts']==1 and jobs[0]['output'];print('PASS: two tabs, one saved draft, one attempt')
 assert d.evaluate('studio.handoff()');print('PASS: unique title handoff; exact evidence:');print(d.locator('#testReport').inner_text())
 bad=d.evaluate("studio.enqueue([{role:'mira',brief:'[FAIL]'},{role:'jules',brief:'Caption'}],{})");d.wait_for_function("async id=>(await studio.list()).some(j=>j.id===id&&j.phase==='blocked')",arg=bad[1]['id']);print('PASS: failed source blocks dependent')
 job=d.evaluate("studio.enqueue([{role:'nova',brief:'Interrupted'}],{})")[0];a.wait_for_function("async id=>(await studio.list()).some(j=>j.id===id&&j.state==='running')",arg=job['id']);a.close();d.wait_for_function('studio.isOwner()');d.wait_for_function("async id=>(await studio.list()).some(j=>j.id===id&&j.state==='done'&&j.attempts===2)",arg=job['id']);print('PASS: closed owner recovery, same job ID, second attempt')
 b.close()
