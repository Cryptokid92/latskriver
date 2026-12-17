const $ = (s) => document.querySelector(s),
  main = $("section"),
  E = (s) =>
    String(s ?? "")
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
const pages = [
  "Oversikt",
  "Skriv låt",
  "Låtduell",
  "Melodiverksted",
  "Gullinjer",
  "Lydbibliotek",
  "Blindtest",
  "Artist-DNA",
  "Album",
  "Smaksanalyse",
];
const icons = ["⌂", "✎", "⇄", "♫", "◇", "▥", "◉", "◎", "◫", "↗"];
const btn = (txt, act, arg = "", primary = false) =>
  `<button data-act="${act}" data-arg="${E(arg)}" class="${primary ? "primary" : ""}">${E(txt)}</button>`;
const go = (n, t = pages[n]) => btn(t, "go", n, true);
const val = (id) => $("#" + id).value.trim();
const field = (name, id, v = "", rows = 0) =>
  `<label>${name}${rows ? `<textarea id="${id}" rows="${rows}">${E(v)}</textarea>` : `<input id="${id}" value="${E(v)}">`}</label>`;
const select = (label, id, list, v) =>
  `<label>${label}<select id="${id}">${list.map((x, i) => `<option value="${i}" ${i == v ? "selected" : ""}>${E(x)}</option>`).join("")}</select></label>`;
const row = (...items) => '<div class="row">' + items.join("") + "</div>";
const grid = (...items) =>
  '<div class="grid">' +
  items.map((x) => "<article>" + x + "</article>").join("") +
  "</div>";
let timeout;
function note(t) {
  const o = $("output");
  o.hidden = false;
  o.textContent = t;
  clearTimeout(timeout);
  timeout = setTimeout(() => (o.hidden = true), 5500);
}
function check(ok, msg) {
  if (!ok) throw Error(msg);
}
async function api(path, data) {
  const r = await fetch(
    "/" + path,
    data
      ? {
          method: "POST",
          headers: { "X-Studio": "1" },
          body: data instanceof File ? data : JSON.stringify(data),
        }
      : {},
  );
  if (!r.ok) throw Error((await r.json()).error || "Kunne ikke lagre");
  return path === "melodi" ? r.blob() : r.json();
}
let db = {
  songs: [],
  clips: [],
  votes: [],
  lines: [],
  albums: [],
  artists: [],
  memory: [],
  ...(await api("state")),
};
async function save(changes) {
  db = await api("state", { ...db, ...changes });
  note("Lagret lokalt");
}
let page = 0,
  song = -1,
  artist = -1,
  album = -1,
  urls = [],
  round = null,
  clock,
  ctx,
  dirty = false;
const latest = (s) => s.versions.at(-1);
const titles = () => db.songs.map((s) => latest(s).title);
const songs = () =>
  db.songs
    .map(
      (s, i) =>
        `<article><h3>${E(latest(s).title)}</h3><p>${E(latest(s).artist)} · ${s.versions.length} versjoner</p>${btn("Åpne", "open", i)}</article>`,
    )
    .reverse()
    .join("");
const profiles = ["sang", "rap", "hoggorm"];
const card = (n, t, num) =>
  `<small>${t}</small><div class="metric">${num}</div>${btn("Åpne →", "go", n)}`;
function home() {
  return (
    `<div class="hero"><svg viewBox="0 0 320 240" aria-hidden="true">${Array.from(
      { length: 54 },
      (_, i) => {
        let h = 8 + Math.abs(Math.sin(i * 0.21) * Math.cos(i * 0.39)) * 196;
        return `<rect x="${6 * i}" y="${120 - h / 2}" width="4" height="${h}" rx="2" fill="#193921"/>`;
      },
    ).join(
      "",
    )}</svg><h2>Hva har du på hjertet?</h2><p>Start med en linje, en melodi eller et utkast fra studioet ditt.</p>${go(1, "＋ Ny låt")}</div>` +
    grid(
      card(5, "Lydklipp", db.clips.length),
      card(4, "Ubrukte gullinjer", db.lines.filter((l) => !l.used).length),
      card(9, "Blinde valg", db.votes.length),
    ) +
    "<h2>Låter</h2>" +
    (songs() || "<p>Her finner du lagrede versjoner av tekstene dine.</p>")
  );
}
function editor(v = song < 0 ? {} : latest(db.songs[song])) {
  const versions = db.songs[song]?.versions || [];
  return (
    row(
      field("Tittel", "title", v.title),
      field("Artist", "artist", v.artist),
      select("Profil", "profile", profiles, v.profile),
    ) +
    field("Sangtekst", "text", v.text, 13) +
    row(
      btn("Lagre versjon", "song", "", true),
      btn("Vis rim og stavelser", "rim"),
      btn("Til gullinjer", "collect"),
      btn("Ny låt", "go", 1),
    ) +
    '<div id="report"></div>' +
    field("Uttaleordbok · én per linje, f.eks. jeg = jæ", "dict", v.dict, 3) +
    row(
      btn("Lag fremføringskopi", "pronounce"),
      btn("Last ned tekst", "download"),
    ) +
    '<div id="spoken"></div>' +
    (versions.length
      ? "<h3>Versjoner</h3>" +
        row(
          ...versions.map((x, i) =>
            btn("v" + (i + 1) + " · " + x.date, "version", i),
          ),
        )
      : "")
  );
}
function duell() {
  return (
    "<p>Lim inn tre skisser fra Låtduell. Rekkefølgen stokkes før du velger en tekst å jobbe videre med.</p>" +
    grid(...[1, 2, 3].map((i) => field("Skisse " + i, "d" + i, "", 10))) +
    btn("Start tekstduell", "duell", "", true)
  );
}
function melody() {
  return (
    field("Tempo i BPM", "bpm", "100") +
    field(
      "Åttendedeler · MIDI 36–96, punktum gir pause, bindestrek holder tonen",
      "notes",
      "60 62 63 - . 62 60 - 67 - 65 63 62 - . .",
    ) +
    btn("Lag melodiskisse", "play", "", true) +
    '<div id="motifs"></div>'
  );
}
function lines() {
  return (
    field("Nye ideer · én per linje", "idea", "", 3) +
    row(
      select("Type", "kind", ["Krok", "Punchline", "Historie", "Signatur"]),
      btn("Legg til", "line", "", true),
    ) +
    field("Søk i banken", "search") +
    '<div id="bank">' +
    bank("") +
    "</div>"
  );
}
function bank(q) {
  return db.lines
    .map((l, i) =>
      l.text.toLowerCase().includes(q.toLowerCase())
        ? `<article><small>${E(l.kind)} · ${l.used ? "Brukt" : "Ledig"}</small><h3>${E(l.text)}</h3>${row(btn(l.used ? "Frigjør" : "Merk brukt", "used", i), btn("Kopier", "copy", i))}</article>`
        : "",
    )
    .reverse()
    .join("");
}
const clipNames = () => db.clips.map((c) => c.name);
function library() {
  return (
    '<p>Importer lokale Suno-filer. Studio lager lydutjevnede kopier av inntil ti minutter per fil.</p><input id="files" type="file" multiple accept="audio/*">' +
    row(
      field("Artist", "who"),
      field("Stilprompt", "style"),
      select("Koble til tekst", "link", ["Ingen", ...titles()]),
    ) +
    btn("Importer lyd", "import", "", true) +
    '<div class="grid">' +
    db.clips
      .map(
        (c, i) =>
          `<article><h3>${E(c.name)}</h3><small>${E(c.artist)} · ${c.sekunder} s · ${c.bpm_anslag ?? "Ukjent"} BPM</small><p>${E(c.style)}</p><canvas data-i="${i}"></canvas><audio controls preload="none" src="/${c.key}.ogg"></audio>${row(btn(c.star ? "★ Favoritt" : "☆ Favoritt", "star", i), c.song >= 0 ? btn("Tekst", "linked", i) : "")}</article>`,
      )
      .reverse()
      .join("") +
    "</div>"
  );
}
const reasons = ["Vokal", "Refreng", "Bass", "Produksjon", "Uttale", "Flow"];
function blind() {
  return db.clips.length < 2
    ? "<p>Importer minst to lydklipp for å sammenligne dem.</p>" + go(5)
    : row(
        ...["A", "B", "C"].map((l, i) =>
          select("Klipp " + (i + 1), "c" + i, clipNames(), i),
        ),
      ) +
        row(
          btn("A/B med de to første", "blind", "2", true),
          db.clips.length >= 3
            ? btn("Hukommelsestest med tre", "blind", "3")
            : "",
        ) +
        "<p>For hukommelsestest bruker du tre refrengklipp med tilknyttet tekst. Etter lytting venter du fem minutter før du skriver det du husker.</p>";
}
function dna() {
  const a = db.artists[artist] || {};
  return (
    row(
      ...db.artists.map((x, i) => btn(x.name, "artist", i)),
      btn("Ny artist", "artist", -1),
    ) +
    field("Artistnavn", "name", a.name) +
    field(
      "Univers · karakterer, steder, historier og signaturer",
      "world",
      a.world,
      5,
    ) +
    btn("Lagre artist", "dna") +
    "<hr><h2>Kryss to låter</h2><p>Lag en bestilling du kan kopiere til Claude Code. Bare kjennetegn og egne føringer brukes.</p>" +
    row(
      select("A · energi og flow", "a", clipNames()),
      select("B · humor og form", "b", clipNames(), 1),
    ) +
    field("Ny historie og føringer", "brief", "", 3) +
    '<label>Eksperimentnivå <span id="level">50</span><input id="chaos" type="range" value="50"></label>' +
    btn("Bygg studiobestilling", "prompt", "", true) +
    '<div id="promptout"></div>'
  );
}
function albums() {
  const a = db.albums[album] || {};
  return (
    row(
      ...db.albums.map((x, i) => btn(x.name, "album", i)),
      btn("Nytt album", "album", -1),
    ) +
    field("Albumtittel", "name", a.name) +
    field("Rød tråd", "story", a.story, 3) +
    row(
      select("Fra låtboka", "pick", titles()),
      btn("Legg til spor", "track"),
    ) +
    field(
      "Sporliste · endre rekkefølge og skriv rollen til hvert spor",
      "tracks",
      a.tracks,
      9,
    ) +
    btn("Lagre album", "albumSave", "", true)
  );
}
function clipText(c) {
  return db.songs[c.song].versions[c.version ?? 0].text;
}
function stats() {
  const fav = db.clips.filter((c) => c.star);
  const summary = reasons
    .map((r) => [r, db.votes.filter((v) => v.why.includes(r)).length])
    .filter((x) => x[1])
    .sort((a, b) => b[1] - a[1])
    .map((x) => x.join(" × "))
    .join(" · ");
  return (
    "<article><h3>Favoritter · " +
    fav.length +
    "</h3><p>" +
    E(fav.map((c) => c.name).join(", ") || "Merk favoritter i lydbiblioteket") +
    "</p><b>" +
    E(summary || "Ingen begrunnelser ennå") +
    "</b></article>" +
    grid(
      ...db.clips.map((c, i) => {
        let v = db.votes.filter((x) => x.win === i),
          n = db.votes.filter((x) => x.ids.includes(i)).length;
        return (
          `<h3>${E(c.name)}</h3><b>${v.length} av ${n} valg</b><p>${E(c.style)}</p>` +
          reasons
            .map((r) => r + " " + v.filter((x) => x.why.includes(r)).length)
            .join(" · ")
        );
      }),
    ) +
    (db.clips.length ? "" : go(5, "Importer første klipp")) +
    "<h2>Hukommelse</h2>" +
    db.memory
      .map(
        (m) =>
          `<article><pre>${E(m.answer)}</pre>${m.texts.map((t) => "<hr><pre>" + E(t) + "</pre>").join("")}</article>`,
      )
      .join("")
  );
}
function render(n = page) {
  page = n;
  observer.disconnect();
  dirty = false;
  clearInterval(clock);
  urls.forEach((u) => URL.revokeObjectURL(u));
  urls = [];
  $("nav").innerHTML = pages
    .map(
      (t, i) =>
        `<button class="${i === page ? "active" : ""}" data-act="go" data-arg="${i}"><span>${icons[i]}</span>${t}</button>`,
    )
    .join("");
  $("header").innerHTML =
    "<h1>" +
    pages[page] +
    "</h1><small>LÅTSKRIVER &nbsp; / &nbsp; STUDIO</small>";
  main.innerHTML = [
    home,
    editor,
    duell,
    melody,
    lines,
    library,
    blind,
    dna,
    albums,
    stats,
  ][page]();
  document.querySelectorAll("canvas").forEach((c) => {
    observer.observe(c);
  });
  window.scrollTo(0, 0);
}
const observer = new IntersectionObserver((entries) =>
  entries.forEach(({ target: c, isIntersecting }) => {
    if (!isIntersecting) return;
    observer.unobserve(c);
    const audio = c.nextElementSibling;
    c.onclick = (e) => {
      if (audio.duration)
        audio.currentTime = (e.offsetX / c.clientWidth) * audio.duration;
    };
    draw(c, audio).catch(() => (c.hidden = true));
  }),
);
async function draw(canvas, audio) {
  ctx ??= new AudioContext({ sampleRate: 8000 });
  const bytes = await (await fetch(audio.src)).arrayBuffer();
  const x = (await ctx.decodeAudioData(bytes)).getChannelData(0);
  canvas.width = 500;
  canvas.height = 80;
  const g = canvas.getContext("2d");
  for (let i = 0; i < 125; i++) {
    let peak = 0;
    for (
      let k = Math.floor((i * x.length) / 125);
      k < ((i + 1) * x.length) / 125;
      k += 4
    )
      peak = Math.max(peak, Math.abs(x[k]));
    const h = Math.min(39, 1 + peak * 50);
    g.fillStyle = "#c1ff74";
    g.fillRect(i * 4, 40 - h, 3, h * 2);
  }
}
function shuffle(a) {
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
function clean() {
  return !dirty || confirm("Forlate ulagrede endringer?");
}
function replace(list, index, v) {
  const next = [...list];
  next[index < 0 ? next.length : index] = v;
  return next;
}
const pick = (i) => Number(val(i));
let drafts;
const actions = {
  go(n) {
    if (clean()) {
      if (+n === 1) song = -1;
      render(+n);
    }
  },
  linked(i) {
    const c = db.clips[i];
    song = c.song;
    render(1);
    main.innerHTML = editor(db.songs[song].versions[c.version ?? 0]);
  },
  open(n) {
    song = +n;
    render(1);
  },
  version(i) {
    if (clean()) {
      main.innerHTML = editor(db.songs[song].versions[i]);
      dirty = false;
    }
  },
  async song() {
    const v = {
      title: val("title"),
      artist: val("artist"),
      profile: pick("profile"),
      text: val("text"),
      dict: val("dict"),
      date: new Date().toLocaleString("nb-NO"),
    };
    check(v.title && v.text, "Fyll ut tittel og tekst");
    const idx = song < 0 ? db.songs.length : song;
    await save({
      songs: replace(db.songs, song, {
        versions: [...(db.songs[song]?.versions || []), v],
      }),
    });
    song = idx;
    render();
  },
  async rim() {
    const report = $("#report");
    check(val("text"), "Skriv en tekst først");
    const r = await api("rim", {
      text: val("text"),
      profile: profiles[pick("profile")],
    });
    report.innerHTML =
      r.seksjoner
        .map(
          (s) =>
            "<article><h3>" +
            E(s.navn) +
            "</h3>" +
            s.linjer
              .map(
                (l) =>
                  `<div><b>${E(l.bokstav)} · ${l.stav}</b> &nbsp; ${E(l.tekst)} <small> / ${E(l.nokkel)}</small></div>`,
              )
              .join("") +
            "</article>",
        )
        .join("") +
      "<pre>" +
      E(
        [...r.advarsler, ...r.sjekk]
          .map((x) => (typeof x === "string" ? x : JSON.stringify(x)))
          .join("\n"),
      ) +
      "</pre>";
  },
  pronounce() {
    let s = val("text");
    for (const rule of val("dict").split("\n").filter(Boolean)) {
      let [a, b] = rule.split("=").map((x) => x.trim());
      check(a && b && /^[\p{L} -]+$/u.test(a), "Bruk ord = lydstaving");
      const re = new RegExp("(?<![\\p{L}])" + a + "(?![\\p{L}])", "giu");
      s = s
        .split("\n")
        .map((l) => (/^\s*[\[{]/.test(l) ? l : l.replace(re, () => b)))
        .join("\n");
    }
    $("#spoken").innerHTML = field("Fremføringskopi", "copytext", s, 9);
  },
  download() {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(
      new Blob([val("text")], { type: "text/plain" }),
    );
    urls.push(a.href);
    a.download = (val("title") || "låt") + ".txt";
    a.click();
  },
  async collect() {
    const x = $("#text"),
      t = x.value.slice(x.selectionStart, x.selectionEnd).trim();
    check(t, "Marker tekst i sangen først");
    await save({
      lines: [...db.lines, { text: t, kind: "Fra " + val("title") }],
    });
  },
  duell() {
    drafts = shuffle([1, 2, 3].map((i) => val("d" + i)));
    check(
      drafts.every(Boolean) && new Set(drafts).size === 3,
      "Legg inn tre ulike skisser",
    );
    main.innerHTML = grid(
      ...drafts.map(
        (t, i) =>
          "<pre>" + E(t) + "</pre>" + btn("Velg " + "ABC"[i], "winner", i),
      ),
    );
  },
  winner(i) {
    song = -1;
    render(1);
    $("#text").value = drafts[i];
    dirty = true;
  },
  async play() {
    const blob = await api("melodi", { bpm: val("bpm"), notes: val("notes") });
    const u = URL.createObjectURL(blob);
    urls.push(u);
    $("#motifs").insertAdjacentHTML(
      "afterbegin",
      `<article><small>${E(val("bpm"))} BPM · ${E(val("notes"))}</small><audio controls src="${u}"></audio><a download="motiv.wav" href="${u}">Last ned WAV</a></article>`,
    );
  },
  async line() {
    check(val("idea"), "Skriv en idé");
    await save({
      lines: db.lines.concat(
        val("idea")
          .split("\n")
          .filter((s) => s.trim())
          .map((text) => ({ text, kind: $("#kind").selectedOptions[0].text })),
      ),
    });
    render();
  },
  async used(i) {
    await save({
      lines: replace(db.lines, +i, { ...db.lines[i], used: !db.lines[i].used }),
    });
    $("#bank").innerHTML = bank(val("search"));
  },
  async copy(i) {
    await navigator.clipboard.writeText(db.lines[i].text);
    note("Kopiert");
  },
  async import() {
    const files = [...$("#files").files];
    check(files.length, "Velg lyd først");
    for (const file of files) {
      note("Analyserer " + file.name);
      const c = await api("audio", file);
      await save({
        clips: [
          ...db.clips,
          {
            ...c,
            name: file.name,
            artist: val("who"),
            style: val("style"),
            song: pick("link") - 1,
            version: db.songs[pick("link") - 1]?.versions.length - 1,
          },
        ],
      });
    }
    render();
  },
  async star(i) {
    await save({
      clips: replace(db.clips, +i, { ...db.clips[i], star: !db.clips[i].star }),
    });
    render();
  },
  blind(n) {
    const ids = shuffle(Array.from({ length: +n }, (_, i) => pick("c" + i)));
    check(new Set(ids).size === +n, "Velg forskjellige klipp");
    if (+n === 3)
      check(
        ids.every((i) => db.clips[i].song >= 0),
        "Alle tre må ha tilknyttet tekst",
      );
    round = { ids, heard: new Set() };
    main.innerHTML =
      grid(
        ...ids.map(
          (i, j) =>
            `<h2>${"ABC"[j]}</h2><audio controls controlslist="nodownload" src="/${db.clips[i].key}.ogg"></audio>`,
        ),
      ) +
      (+n === 2
        ? row(
            ...reasons.map(
              (r) => `<label><input type="checkbox" value="${r}">${r}</label>`,
            ),
          ) +
          row(btn("Velg A", "vote", 0, true), btn("Velg B", "vote", 1, true))
        : btn("Start fem minutter", "wait", "", true));
    main.querySelectorAll("audio").forEach(
      (a, j) =>
        (a.ontimeupdate = () => {
          if (a.currentTime > 0.5) round.heard.add(j);
        }),
    );
  },
  async vote(n) {
    check(round.heard.size === 2, "Hør på begge først");
    const win = round.ids[n];
    await save({
      votes: [
        ...db.votes,
        {
          ids: round.ids,
          win,
          why: Array.from(main.querySelectorAll(":checked"), (e) => e.value),
        },
      ],
    });
    main.innerHTML =
      "<h2>Du valgte " +
      E(db.clips[win].name) +
      "</h2>" +
      row(go(6, "Ny runde"), go(9));
  },
  wait() {
    check(round.heard.size === 3, "Hør på alle tre først");
    const end = Date.now() + 300000;
    main.innerHTML =
      '<h2 id="timer">5:00</h2><p>Bli i denne visningen. Skriv ned det du husker når tiden er ute.</p>';
    clock = setInterval(() => {
      let s = Math.ceil((end - Date.now()) / 1000);
      if (s <= 0) {
        clearInterval(clock);
        main.innerHTML =
          field("Hva husker du?", "answer", "", 6) +
          btn("Sammenlign", "recall");
      } else
        $("#timer").textContent =
          Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
    }, 500);
  },
  async recall() {
    const answer = val("answer");
    check(answer, "Skriv hva du husker");
    const texts = round.ids.map((i) => clipText(db.clips[i]));
    await save({ memory: [{ answer, texts }, ...db.memory] });
    render(9);
  },
  artist(i) {
    if (clean()) {
      artist = +i;
      render();
    }
  },
  async dna() {
    const name = val("name");
    check(name, "Skriv artistnavn");
    const idx = artist < 0 ? db.artists.length : artist;
    await save({
      artists: replace(db.artists, artist, { name, world: val("world") }),
    });
    artist = idx;
    dirty = false;
  },
  prompt() {
    check(
      db.clips.length >= 2 && pick("a") !== pick("b"),
      "Velg to ulike klipp",
    );
    const [a, b] = ["a", "b"].map((i) => db.clips[pick(i)]);
    const level = pick("chaos");
    const brief = `/studio ${val("name")} – ${val("brief")}
Univers: ${val("world")}
Egne favoritter for artisten: ${
      db.clips
        .filter((c) => c.star && c.artist === val("name") && c.artist)
        .map((c) => c.style)
        .filter(Boolean)
        .join(" | ") || "ingen stilnotater"
    }
A – bruk puls ${a.bpm_anslag ?? "fri"} og energikurve ${a.energi_8.join(" / ")}. Stil: ${a.style}
B – bruk humor og form fra disse beskrivelsene: ${b.style}. ${
      b.song >= 0
        ? clipText(b)
            .match(/^\[.+\]/gm)
            ?.join(" ") || ""
        : ""
    }
Eksperimentnivå ${level}/100: ${level < 25 ? "klassisk struktur" : level < 55 ? "uventede detaljer" : level < 80 ? "bryt forventningene i broen" : "uvanlig forteller og form"}.
Skriv ny historie og originale linjer. La fem kritikere vurdere publikumssvar, energi, naturlig flow, minneverdi og grunner til å hoppe over låta hver for seg. Prioriter overlappende funn. Marker simulert tilbakemelding.`;
    $("#promptout").innerHTML = field(
      "Kopier til Claude Code",
      "command",
      brief,
      10,
    );
  },
  album(i) {
    if (clean()) {
      album = +i;
      render();
    }
  },
  track() {
    check(db.songs.length, "Lagre en låt først");
    $("#tracks").value = [val("tracks"), titles()[pick("pick")]]
      .filter(Boolean)
      .join("\n");
    dirty = true;
  },
  async albumSave() {
    check(val("name"), "Skriv albumtittel");
    const idx = album < 0 ? db.albums.length : album;
    await save({
      albums: replace(db.albums, album, {
        name: val("name"),
        story: val("story"),
        tracks: val("tracks"),
      }),
    });
    album = idx;
    render();
  },
};
document.addEventListener(
  "play",
  (e) =>
    document.querySelectorAll("audio").forEach((a) => {
      if (a !== e.target) a.pause();
    }),
  true,
);
document.oninput = (e) => {
  if ([1, 2, 4, 7, 8].includes(page) && e.target.id !== "search") dirty = true;
  if (e.target.id === "search") $("#bank").innerHTML = bank(val("search"));
  if (e.target.id === "chaos") $("#level").textContent = val("chaos");
};
window.onbeforeunload = (e) => {
  if (dirty) {
    e.preventDefault();
    e.returnValue = true;
  }
};
let busy = false;
document.onclick = async (e) => {
  const b = e.target.closest("button");
  if (!b || busy) return;
  busy = true;
  b.disabled = true;
  try {
    await actions[b.dataset.act](b.dataset.arg);
  } catch (err) {
    note(err.message);
  } finally {
    busy = false;
    b.disabled = false;
  }
};
render();
