// Paste this whole file into the built-in browser's script tool (browser_repl) once per session.
// It needs three variables set first:  gh = an open tab,  REPO = 'whattobuildai',  b64 = the packed files (see tools/README.md).
// Then call:  await pushDir('data/blog', 'Blog: <post title>')   once per folder that has changed files.
pushDir = async (dir, msg) => {
  await gh.page.goto("https://github.com/benjiesiegel1414/" + REPO + "/upload/main" + (dir ? '/' + dir : ''));
  await gh.page.bringToFront();
  await gh.page.locator('#upload-manifest-files-input').waitFor({ state: 'attached', timeout: 10000 });
  await gh.page.evaluate(() => { window.__b = ''; });
  for (let i = 0; i < b64.length; i += 120000) await gh.page.evaluate(p => { window.__b += p; }, b64.slice(i, i + 120000));
  const names = await gh.page.evaluate(async ([dir, msg]) => {
    const s = window.__b.replace(/-/g, '+').replace(/_/g, '/');
    const bin = Uint8Array.from(atob(s), c => c.charCodeAt(0));
    const u = new Uint8Array(await new Response(new Blob([bin]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
    let o = 0; const td = new TextDecoder(), dt = new DataTransfer(), names = [];
    while (o + 512 <= u.length) {
      let nm = td.decode(u.subarray(o, o + 100)).replace(/\0.*$/, ''); if (!nm) break;
      const pre = td.decode(u.subarray(o + 345, o + 500)).replace(/\0.*$/, ''); if (pre) nm = pre + '/' + nm;
      const size = parseInt(td.decode(u.subarray(o + 124, o + 136)).replace(/\0.*$/, '').trim(), 8) || 0;
      const type = String.fromCharCode(u[o + 156]); nm = nm.replace(/^\.\//, '');
      const d = nm.includes('/') ? nm.slice(0, nm.lastIndexOf('/')) : '';
      if ((type === '0' || type === '\0') && d === dir) { const f = nm.slice(nm.lastIndexOf('/') + 1); dt.items.add(new File([u.slice(o + 512, o + 512 + size)], f)); names.push(f + ':' + size); }
      o += 512 + Math.ceil(size / 512) * 512;
    }
    if (!names.length) return names;
    const inp = document.querySelector('#upload-manifest-files-input'); inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true }));
    const c = document.querySelector('#commit-summary-input');
    Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(c, msg); c.dispatchEvent(new Event('input', { bubbles: true }));
    return names;
  }, [dir, msg]);
  console.log(dir || '(root)', names.join(' '));
  if (!names.length) return;
  await gh.page.waitForFunction(n => document.querySelectorAll('.js-manifest-file-entry').length >= n + 1, names.length, { timeout: 30000 });
  await gh.page.getByRole('button', { name: 'Commit changes' }).click();
  await gh.page.waitForURL(u => !u.pathname.includes('/upload'), { timeout: 25000 });
  console.log('committed', dir || '(root)');
};
