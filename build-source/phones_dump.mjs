/* Reads the phone library of the Tamil Mobiles site (imadras/tamilmobiles-website) and prints one JSON list
   with what the AXESS model finder needs: name, year, photo file, charging port, charger watts, jack, wireless, memory card,
   and whether the maker still sells it in India (Tamil Mobiles' own sale status, src/status.mjs: new, on sale or stopped).
   Run by phones_update.py:  node phones_dump.mjs /path/to/tamilmobiles-website  */
import fs from 'fs';
const TM = (process.argv[2] || '../tamilmobiles-website').replace(/\/$/, '') + '/';
const M = await import(TM + 'src/models.mjs');
const { SHOTS, shot } = await import(TM + 'src/gallery.mjs');
const { STATUS } = await import(TM + 'src/status.mjs');
const C = await import(TM + 'src/content.mjs'), P2 = await import(TM + 'src/phones2.mjs'), P3 = await import(TM + 'src/phones3.mjs');
const FULL = {}; for (const p of [...C.P, ...P2.P2, ...P3.P3]) FULL[p.pg] = p;
// photo map of the full pages (render.mjs keeps it private, so read it from the file)
const rsrc = fs.readFileSync(TM + 'src/render.mjs', 'utf8');
const pm = rsrc.match(/const photo=(\{[\s\S]*?\]\})/);
const PHOTO = pm ? Function('return ' + pm[1])() : {};
const out = [];
for (const key in M.LIST) {
  for (const r of M.LIST[key].rows) {
    const [year, name, , , , id] = r;
    if (!id) continue;
    const md = M.MD[id], s = (md && md.s) || {}, full = FULL[id];
    let img = null;
    const sh = SHOTS[id];
    if (sh && sh[0]) img = sh[0][1];
    if (!img && full && PHOTO[full.im]) img = '/img/' + PHOTO[full.im][0].replace(/\.webp$/, '') + '|full';
    let credit = '';
    if (!img && md && md.img) { img = md.img[0]; credit = md.img[3] + ', ' + md.img[4]; }
    const remote = img && !img.startsWith('/img/') && !/^https?:/.test(img) ? shot(img, 400).replace(/&amp;/g, '&') : (img && /^https?:/.test(img) ? img : '');
    const fullImg = full && PHOTO[full.im] ? '/img/' + PHOTO[full.im][0] : '';
    out.push({ key, year, name, id, img, remote, credit, fullImg, port: s.port || '', bat: s.bat || (full && full.batt) || '', jack: s.jack || '', wl: s.wl || '', rom: s.rom || '',
      sold: (STATUS.get(id) || ['old'])[0] !== 'old', tm: fs.existsSync(TM + 'site/en/' + id + '.html') });
  }
}
process.stdout.write(JSON.stringify(out));
