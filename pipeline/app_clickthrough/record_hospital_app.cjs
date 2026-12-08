// APP CLICK-THROUGH (Thanksgiving v2, his note 2026-12-08: "you could have screenshotted and clicked through buttons").
// What : opens one of his apps (here the hospital app) (a LOCAL build from the repo, served by scripts/screens/serve.sh with made-up data and the
//        neutral brand "Demo Hospital") at phone size, and records real taps on real screens, one short video per screen.
//        A soft ring shows each tap. Writes app/f_<name>/NNNN.png (sharp 3x screenshots) and times.json.
//        Then: python3 frames_to_clip.py (joins them into a smooth 30 fps clip).
// Never: the live or testing site, real patient data, the client's name (the receipt screen prints it: not used).
const { chromium } = require('playwright')
const R = process.env.APP_REPO          // the app's checkout (its scripts/screens/mock.cjs gives made-up data)
const { signIn, mockSupabase } = require(R + '/scripts/screens/mock.cjs')
const ALL = require(R + '/scripts/screens/screens-list.cjs').SCREENS
const pick = (path, waitFor) => ALL.find((x) => x.path === path && x.waitFor === waitFor)
const RING = () => {
  document.addEventListener('pointerdown', (e) => {
    const d = document.createElement('div')
    d.style.cssText = `position:fixed;left:${e.clientX - 22}px;top:${e.clientY - 22}px;width:44px;height:44px;border-radius:50%;` +
      'background:rgba(43,107,255,0.35);border:3px solid rgba(43,107,255,0.9);pointer-events:none;z-index:99999;transition:all .45s ease-out'
    document.body.appendChild(d)
    requestAnimationFrame(() => { d.style.transform = 'scale(1.8)'; d.style.opacity = '0' })
    setTimeout(() => d.remove(), 600)
  }, true)
}
async function tap(p, loc) {
  const box = await loc.boundingBox(); if (!box) return
  const x = box.x + box.width / 2, y = box.y + box.height / 2
  await p.mouse.move(x, y, { steps: 8 }); await p.waitForTimeout(250); await p.mouse.down(); await p.mouse.up()
}
async function glide(p, dy, ms) { const n = Math.round(ms / 40); for (let i = 0; i < n; i++) { await p.mouse.wheel(0, dy / n); await p.waitForTimeout(40) } }
const SEGS = {
  staff: [pick('/admin/', 'Tap a name'), async (p) => {
    await p.waitForTimeout(1200); await tap(p, p.getByText(process.env.TAP_NAME || 'Online').locator('xpath=ancestor::*[2]').first()); await p.waitForTimeout(1800)
    await glide(p, 350, 1500); await p.waitForTimeout(800) }],
  activity: [pick('/admin/?tab=activity', 'activities today'), async (p) => {
    await p.waitForTimeout(1000); await tap(p, p.getByText('Show all 6').first()); await p.waitForTimeout(1200)
    await glide(p, 500, 2200); await p.waitForTimeout(600) }],
  money: [pick('/history/', 'Money taken by everybody'), async (p) => {
    await p.waitForTimeout(1500); await glide(p, 450, 2200); await p.waitForTimeout(800) }],
  debts: [pick('/debts/', 'Outstanding balances'), async (p) => {
    await p.waitForTimeout(1500); await glide(p, 250, 1200); await p.waitForTimeout(800) }],
}
;(async () => {
  // Playwright's own recordVideo draws at 1 CSS pixel: small and soft on a 1080 wide video (Thanksgiving v2a).
  // Instead: sharp screenshots at 3x, as fast as they come (8 to 12 a second), each with its time.
  const fs = require('fs')
  const b = await chromium.launch()
  for (const name of (process.argv[2] || Object.keys(SEGS).join(',')).split(',')) {
    const [s, act] = SEGS[name]
    const dir = `app/f_${name}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true })
    const ctx = await b.newContext({ viewport: { width: 430, height: 932 }, deviceScaleFactor: 3 })
    await signIn(ctx, { role: s.role ?? 'admin', medical: true, admin: true, ...(s.roomId ? { roomId: s.roomId } : {}) })
    const p = await ctx.newPage(); await p.addInitScript(RING); await mockSupabase(p, s.extra ?? {})
    await p.goto('http://127.0.0.1:3100' + s.path); await p.getByText(s.waitFor).first().waitFor({ timeout: 15000 })
    let on = true; const t0 = Date.now(); const times = []
    const grab = (async () => { let k = 0; while (on) { await p.screenshot({ path: `${dir}/${String(k).padStart(4, '0')}.png`, animations: 'allow' }); times.push((Date.now() - t0) / 1000); k++ } })()
    await act(p); on = false; await grab
    fs.writeFileSync(`${dir}/times.json`, JSON.stringify(times)); await ctx.close(); console.log('wrote', name, times.length, 'frames in', times.at(-1), 's')
  }
  await b.close()
})()
