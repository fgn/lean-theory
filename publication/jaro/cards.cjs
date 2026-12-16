// Layout uses the original plate at its full aspect ratio. The numbers come from the trials.
const fs = require('node:fs')
const path = require('node:path')
const { chromium } = require('playwright-core')
const samples = path.join(__dirname, '../../experiments/jaro/cursors/samples')
const out = path.join(__dirname, 'cards')
const plate = fs.readFileSync(path.join(__dirname, '../site/assets/bird-and-frog.png')).toString('base64')
const navy = '#081f50',
  blue = '#164ad6',
  sky = '#96befd',
  pale = '#deeaff'
const ink = '#09265c',
  muted = '#4c6088',
  orange = '#ff5920',
  rust = '#bc3b0d',
  white = '#ffffff'
const sans = 'Inter Display, Inter, sans-serif',
  serif = 'Bitstream Charter,serif',
  mono = 'JetBrains Mono,monospace'
function medians(metric) {
  const rows = fs
    .readFileSync(path.join(samples, 'paths.tsv'), 'utf8')
    .trim()
    .split('\n')
    .slice(1)
    .map((r) => r.split('\t'))
    .filter((r) => r[0] === metric && r[1] === 'repository_paths')
  if (rows.length !== 12 || rows.some((r) => r[6] !== '10')) throw Error('Expected 12 trials on CPU 10')
  return [7, 8, 9, 10].map((i) => {
    const a = rows.map((r) => +r[i]).sort((a, b) => a - b)
    return (a[5] + a[6]) / 2
  })
}
const jaro = medians('jaro'),
  jw = medians('jaro_winkler')
const ratio = (a, b) => (a / b).toFixed(2) + '×'
let svg
function add(s) {
  svg += s + '\n'
}
function rect(x, y, w, h, c, r = 0) {
  add(`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"/>`)
}
function dot(x, y, r, c) {
  add(`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`)
}
function stroke(d, c, w = 2, dashes = '') {
  add(
    `<path d="${d}" stroke="${c}" stroke-width="${w}" stroke-dasharray="${dashes || 'none'}" stroke-linecap="round" fill="none"/>`,
  )
}
function line(x, y, x1, y1, c, w = 2) {
  stroke(`M${x} ${y} L${x1} ${y1}`, c, w)
}
function t(
  x,
  y,
  s,
  size = 40,
  c = ink,
  weight = 550,
  family = sans,
  spacing = 0,
  anchor = 'start',
  italic = false,
) {
  add(
    `<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="${family}" font-size="${size}" font-style="${italic ? 'italic' : 'normal'}" font-weight="${weight}" letter-spacing="${spacing}" fill="${c}">${s}</text>`,
  )
}
function small(x, y, s, c = blue, anchor = 'start', size = 27) {
  t(x, y, s, size, c, 650, mono, 1.3, anchor)
}
function orbit(x, y, scale, c) {
  add(`<g transform="translate(${x} ${y}) scale(${scale}) rotate(-29)">`)
  add(`<ellipse rx="47" ry="17" stroke="${c}" stroke-width="2.6" fill="none"/>`)
  dot(0, 0, 14, orange)
  dot(39, -10, 5, c)
  add('</g>')
}
function page(n, subject, dark = false) {
  const c = dark ? white : ink,
    minor = dark ? sky : muted
  svg = '<svg width="1920" height="1080" xmlns="http://www.w3.org/2000/svg">'
  rect(0, 0, 1920, 1080, dark ? navy : white)
  orbit(137, 94, 1, c)
  t(207, 106, 'Theory Builder', 42, c, 755, sans, -1)
  small(1825, 104, subject + '     /     0' + n + '/04', minor, 'end')
}
function foot(message, dark = false) {
  line(98, 951, 1823, 951, dark ? '#40568a' : '#c3d1ec', 2)
  small(98, 1014, 'fgn/lean-theory', dark ? white : ink)
  t(1823, 1014, message, 34, dark ? sky : muted, 520, sans, 0, 'end')
}
const deck = {}
function finish(slug) {
  deck[slug] = svg + '</svg>'
}
page(1, 'JARO IN MOJO')
add(`<image href="data:image/png;base64,${plate}" x="770" y="185" width="1095" height="730"/>`)
t(89, 302, 'What can', 116, ink, 770, sans, -5.7)
t(89, 455, 'Jaro', 126, blue, 700, serif, -4, 'start', true)
t(89, 606, 'skip?', 116, ink, 770, sans, -5.7)
line(99, 667, 192, 667, orange, 10)
t(94, 801, ratio(jaro[1], jaro[3]), 120, blue, 770, sans, -5)
t(98, 876, 'Speedup over original Mojo', 44, ink, 570, sans, -1)
foot(
  '3,080 path pairs   /   ' +
    jaro[1].toFixed(2) +
    ' → ' +
    jaro[3].toFixed(2) +
    ' ns per call   /   same P-core',
)
finish('01-jaro')
page(2, 'THE SKILL', true)
t(91, 253, 'Four agents, four guesses.', 103, white, 720, sans, -4)
t(96, 334, 'Can we skip work and still pick exactly the same letters?', 51, sky, 520, sans, -1)
const labels = ['Compare wider blocks', 'Count by position', 'Group four rows', 'Remember misses']
const results = ['No clear gain', 'No clear gain', 'Short strings', 'Uneven lengths']
const axis = 624
for (let i = 0; i < 4; i++) {
  const y = 463 + i * 108,
    c = i < 2 ? '#aec4eb' : white
  stroke(`M363 ${axis} C515 ${axis} 460 ${y} 596 ${y}`, i < 2 ? '#657fad' : '#90baff', 4)
  dot(597, y, 10, i < 2 ? '#96aad3' : orange)
  t(640, y + 17, labels[i], 52, c, 620, sans, -1)
  if (i < 2) {
    line(1308, y - 10, 1328, y + 10, sky, 5)
    line(1328, y - 10, 1308, y + 10, sky, 5)
  } else {
    stroke(`M1304 ${y} l11 11 l20 -23`, orange, 6)
  }
  t(1360, y + 16, results[i], 48, i < 2 ? sky : white, 570, sans, -0.8)
}
for (const [rx, ry, angle] of [
  [152, 85, -32],
  [142, 78, 32],
  [137, 137, 0],
]) {
  add(
    `<ellipse cx="227" cy="624" rx="${rx}" ry="${ry}" transform="rotate(${angle} 227 624)" stroke="#799ee4" stroke-width="2" fill="none"/>`,
  )
}
dot(227, 624, 69, orange)
t(227, 655, '?', 95, navy, 750, sans, 0, 'middle')
dot(364, 624, 10, white)
dot(116, 546, 8, white)
t(
  95,
  899,
  'Fresh agents try unseen cases. Lean checks the rules. Benchmarks decide what stays.',
  40,
  white,
  520,
  sans,
  -0.25,
)
foot('Jaro in Mojo   /   Two ideas had no clear gain on file paths.', true)
finish('02-swarm')
page(3, 'THE PROOF')
t(92, 246, 'A miss tells you where to start.', 100, ink, 745, sans, -4.2)
t(96, 318, 'Match AAA against XBAXAX. Each A can reach two places either way.', 45, muted, 500, sans, -0.5)
small(1805, 374, 'CURSOR', muted, 'end', 25)
for (let i = 0; i < 3; i++) {
  const y = 449 + 145 * i,
    end = i + 2,
    base = [0, 3, 4][i]
  small(100, y + 11, ['FIRST A', 'NEXT A', 'LAST A'][i], muted, 'start', 30)
  for (let j = 0; j < 6; j++) {
    const x = 427 + j * 138
    rect(
      x - 59,
      y - 56,
      118,
      112,
      j === end ? (i === 1 ? orange : blue) : j < base ? '#edf1f8' : j < end ? pale : '#f8faff',
      13,
    )
    t(x, y + 24, 'XBAXAX'[j], 69, j === end ? white : j < base ? '#7788a4' : ink, 700, mono, 0, 'middle')
    if (j < base) line(x - 40, y + 40, x + 40, y - 40, '#91a1bb', 4)
  }
  stroke(`M368 ${y + 59} v6 h${118 + 138 * end} v-6`, i === 1 ? rust : blue, 4)
  t(1260, y + 15, ['Hit at 2', 'Miss at 3', 'Hit at 4'][i], 51, i === 1 ? rust : ink, 690, sans, -1)
  small(1805, y + 14, ['0 → 3', '3 → 4', '4 → 5'][i], blue, 'end', 37)
}
t(
  97,
  895,
  'One cursor per letter. After a miss, skip everything the window just ruled out.',
  43,
  ink,
  580,
  sans,
  -0.55,
)
foot('Cursor model   /   Zero-based positions   /   Lean   reference_exact_cursor')
finish('03-cursor')
page(4, 'THE BENCHMARK')
t(89, 244, 'Jaro on one performance core', 97, ink, 760, sans, -4.1)
t(
  96,
  317,
  '3,080 repository path pairs. Median nanoseconds per call. Lower is faster.',
  44,
  muted,
  510,
  sans,
  -0.5,
)
const names = ['Original Mojo', 'RapidFuzz C++', 'Mojo, first study', 'Mojo, new search']
const commits = ['3f22c1d', '4f1b40c', '7bbc341', 'b845ab9']
for (const [x, word, align] of [
  [115, 'BUILD', 'start'],
  [605, 'COMMIT', 'start'],
  [1327, 'JARO', 'end'],
  [1796, 'JARO–WINKLER', 'end'],
])
  small(x, 411, word, muted, align)
for (const [row, index] of [1, 0, 2, 3].entries()) {
  const y = 493 + 97 * row,
    win = row === 3
  if (win) rect(92, y - 64, 1736, 95, blue, 13)
  else line(99, y - 58, 1820, y - 58, '#d7e1f4')
  t(114, y, names[row], 46, win ? white : ink, win ? 735 : 555, sans, -0.6)
  t(604, y, commits[row], 37, win ? white : muted, 500, mono)
  rect(851, y - 28, (263 * jaro[index]) / jaro[1], 24, win ? white : row === 1 ? orange : '#a6bae6', 4)
  for (const [x, data] of [
    [1327, jaro],
    [1796, jw],
  ])
    t(x, y, data[index].toFixed(2), 48, win ? white : ink, win ? 750 : 540, mono, -1, 'end')
}
t(
  97,
  899,
  'Jaro was ' +
    ratio(jaro[1], jaro[3]) +
    ' as fast as original Mojo and ' +
    ratio(jaro[0], jaro[3]) +
    ' as fast as RapidFuzz C++.',
  45,
  ink,
  625,
  sans,
  -0.4,
)
foot('12 rotating trials   /   Intel i9-14900HX   /   CPU 10   /   prepared inputs')
finish('04-results')
async function main() {
  fs.mkdirSync(out, { recursive: true })
  const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome' })
  try {
    const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } })
    for (const [name, markup] of Object.entries(deck)) {
      await page.setContent('<style>body{margin:0}</style>' + markup)
      await page.evaluate(() => document.fonts.ready)
      const problems = await page.evaluate(() => {
        const boxes = Array.from(document.querySelectorAll('text'), (t) => [t.textContent, t.getBBox()])
        const errors = []
        for (const [s, b] of boxes) {
          if (b.x < 40 || b.x + b.width > 1880 || b.y < 30 || b.y + b.height > 1050)
            errors.push([s, 'unsafe edge'])
          for (const [other, r] of boxes)
            if (
              b !== r &&
              Math.min(b.x + b.width, r.x + r.width) > Math.max(b.x, r.x) + 2 &&
              Math.min(b.y + b.height, r.y + r.height) > Math.max(b.y, r.y) + 2
            )
              errors.push([s, other])
        }
        return errors
      })
      const file = path.join(out, name + '.png')
      await page.screenshot({ path: file })
      console.log(name, fs.statSync(file).size, problems)
      if (fs.statSync(file).size > 5000000 || problems.length) process.exitCode = 1
    }
  } finally {
    await browser.close()
  }
}
main().catch((e) => {
  console.error(e)
  process.exitCode = 1
})
