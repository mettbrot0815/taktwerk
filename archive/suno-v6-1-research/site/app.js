/* Suno v6.1 Field Notes — presentation interactions (vanilla JS, no dependencies) */
(() => {
  'use strict';

  document.documentElement.classList.add('js');

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const pad = (n) => String(n).padStart(2, '0');
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ------------------------------------------------------------------ */
  /* Slide data & navigation                                             */
  /* ------------------------------------------------------------------ */

  const slides = $$('.slide');
  const dotsWrap = $('#dots');
  const overview = $('#overview');
  const overviewGrid = $('#overviewGrid');
  const overviewBtn = $('#overviewBtn');
  const overviewClose = $('#overviewClose');
  const counter = $('#slideCounter');
  const topSection = $('#topSection');
  const progressBar = $('#progressBar');
  const toast = $('#toast');
  let current = 0;
  let lastFocus = null;
  let toastTimer = null;

  slides.forEach((slide, i) => {
    const dot = document.createElement('button');
    dot.type = 'button';
    dot.className = 'dot-btn';
    dot.dataset.tip = `${pad(i + 1)} · ${slide.dataset.title || 'Slide'}`;
    dot.setAttribute('aria-label', `Go to slide ${i + 1}: ${slide.dataset.title || ''}`);
    dot.addEventListener('click', () => goTo(i));
    dotsWrap.appendChild(dot);

    const item = document.createElement('button');
    item.type = 'button';
    item.className = 'overview-item';
    item.innerHTML = `<span>${pad(i + 1)}</span><strong>${slide.dataset.title || 'Slide'}</strong><small>${slide.dataset.sub || ''}</small>`;
    item.addEventListener('click', () => {
      closeOverview(false);
      goTo(i);
    });
    overviewGrid.appendChild(item);
  });

  function goTo(i) {
    const idx = Math.max(0, Math.min(slides.length - 1, i));
    slides[idx].scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
    setActive(idx);
  }

  function setActive(i) {
    if (i === current) return;
    current = i;
    $$('.dot-btn').forEach((d, idx) => {
      d.classList.toggle('active', idx === i);
      if (idx === i) d.setAttribute('aria-current', 'true');
      else d.removeAttribute('aria-current');
    });
    counter.textContent = `${pad(i + 1)} / ${pad(slides.length)}`;
    topSection.textContent = slides[i].dataset.title || '';
  }

  function updateScrollUI() {
    const y = window.scrollY + window.innerHeight * 0.36;
    let idx = 0;
    for (let i = 0; i < slides.length; i += 1) {
      if (slides[i].offsetTop <= y) idx = i;
    }
    setActive(idx);
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
    progressBar.style.width = `${pct}%`;
  }

  let scrollTicking = false;
  window.addEventListener('scroll', () => {
    if (scrollTicking) return;
    scrollTicking = true;
    requestAnimationFrame(() => {
      updateScrollUI();
      scrollTicking = false;
    });
  }, { passive: true });
  window.addEventListener('resize', updateScrollUI);

  // Reveal on scroll (progressive enhancement; content is visible without JS)
  if ('IntersectionObserver' in window) {
    const revealObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('in-view');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    slides.forEach((s) => revealObserver.observe(s));
  } else {
    slides.forEach((s) => s.classList.add('in-view'));
  }
  slides[0].classList.add('in-view');

  // Hero jump button
  $$('[data-jump]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const idx = slides.findIndex((s) => s.id === btn.dataset.jump);
      if (idx >= 0) goTo(idx);
    });
  });

  // Keyboard navigation
  function openOverview() {
    lastFocus = document.activeElement;
    overview.hidden = false;
    document.body.classList.add('overview-open');
    overviewClose.focus();
  }
  function closeOverview(restoreFocus = true) {
    if (overview.hidden) return;
    overview.hidden = true;
    document.body.classList.remove('overview-open');
    if (restoreFocus && lastFocus && typeof lastFocus.focus === 'function') lastFocus.focus();
  }

  overviewBtn.addEventListener('click', openOverview);
  overviewClose.addEventListener('click', () => closeOverview());
  overview.addEventListener('click', (event) => {
    if (event.target === overview) closeOverview();
  });

  document.addEventListener('keydown', (event) => {
    if (event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey) return;
    const tag = document.activeElement && document.activeElement.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;

    if (!overview.hidden) {
      if (event.key === 'Escape' || event.key.toLowerCase() === 'o') {
        event.preventDefault();
        closeOverview();
      }
      return;
    }

    switch (event.key) {
      case 'ArrowDown':
      case 'ArrowRight':
      case 'PageDown':
        event.preventDefault();
        goTo(current + 1);
        break;
      case 'ArrowUp':
      case 'ArrowLeft':
      case 'PageUp':
        event.preventDefault();
        goTo(current - 1);
        break;
      case 'Home':
        event.preventDefault();
        goTo(0);
        break;
      case 'End':
        event.preventDefault();
        goTo(slides.length - 1);
        break;
      case 'o':
      case 'O':
        event.preventDefault();
        openOverview();
        break;
      default:
        break;
    }
  });

  /* ------------------------------------------------------------------ */
  /* Hero canvas — radial audio spectrum                                 */
  /* ------------------------------------------------------------------ */

  (function initHeroCanvas() {
    const canvas = $('#waveCanvas');
    const hero = $('.hero');
    if (!canvas || !canvas.getContext) return;
    const ctx = canvas.getContext('2d');
    let width = 0;
    let height = 0;
    let rafId = null;
    let visible = true;
    let t = 0;

    function resize() {
      const rect = canvas.getBoundingClientRect();
      width = Math.max(1, rect.width);
      height = Math.max(1, rect.height);
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    function mixColor(a, b, m) {
      return `rgb(${Math.round(a[0] + (b[0] - a[0]) * m)},${Math.round(a[1] + (b[1] - a[1]) * m)},${Math.round(a[2] + (b[2] - a[2]) * m)})`;
    }

    function draw() {
      if (!width || !height) return;
      ctx.clearRect(0, 0, width, height);
      const cx = width * 0.54;
      const cy = height * 0.5;
      const maxR = Math.min(width, height) * 0.43;
      const innerR = maxR * 0.56;
      const bars = 120;
      const coral = [255, 107, 74];
      const cyan = [92, 225, 230];

      // Core glow
      const glow = ctx.createRadialGradient(cx, cy, 0, cx, cy, maxR * 0.72);
      glow.addColorStop(0, 'rgba(255, 107, 74, 0.16)');
      glow.addColorStop(0.45, 'rgba(179, 156, 255, 0.06)');
      glow.addColorStop(1, 'rgba(0, 0, 0, 0)');
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(cx, cy, maxR * 0.72, 0, Math.PI * 2);
      ctx.fill();

      // Rings
      [innerR, maxR * 0.3].forEach((r, i) => {
        ctx.beginPath();
        ctx.arc(cx, cy, r, 0, Math.PI * 2);
        ctx.strokeStyle = `rgba(255,255,255,${i === 0 ? 0.08 : 0.055})`;
        ctx.lineWidth = 1;
        ctx.stroke();
      });

      ctx.lineCap = 'round';
      for (let i = 0; i < bars; i += 1) {
        const a = (i / bars) * Math.PI * 2 - Math.PI / 2;
        const w1 = 0.5 + 0.5 * Math.sin(i * 0.43 + t * 1.0);
        const w2 = 0.5 + 0.5 * Math.sin(i * 0.17 - t * 0.62 + 1.4);
        const w3 = 0.5 + 0.5 * Math.cos(i * 0.71 + t * 0.35);
        const energy = w1 * w2 * 0.78 + w3 * 0.22;
        const r0 = innerR + 2;
        const r1 = r0 + maxR * (0.035 + 0.32 * energy);
        const x0 = cx + Math.cos(a) * r0;
        const y0 = cy + Math.sin(a) * r0;
        const x1 = cx + Math.cos(a) * r1;
        const y1 = cy + Math.sin(a) * r1;
        const mix = (Math.cos(a - 0.7) + 1) / 2;
        ctx.strokeStyle = mixColor(coral, cyan, mix).replace('rgb', 'rgba').replace(')', `,${0.2 + 0.58 * energy})`);
        ctx.lineWidth = 1.1 + energy * 1.9;
        ctx.beginPath();
        ctx.moveTo(x0, y0);
        ctx.lineTo(x1, y1);
        ctx.stroke();
      }

      // Orbiting highlight dots
      for (let j = 0; j < 5; j += 1) {
        const a = t * (0.16 + j * 0.035) + j * 1.3;
        const r = innerR + maxR * (0.1 + 0.04 * Math.sin(t + j));
        const x = cx + Math.cos(a) * r;
        const y = cy + Math.sin(a) * r;
        const color = j % 2 === 0 ? '92, 225, 230' : '255, 200, 87';
        ctx.fillStyle = `rgba(${color}, 0.6)`;
        ctx.beginPath();
        ctx.arc(x, y, 1.8, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    function tick() {
      t += 0.014;
      draw();
      if (!reduceMotion && visible) rafId = requestAnimationFrame(tick);
      else rafId = null;
    }
    function ensureLoop() {
      if (rafId === null) tick();
    }
    function stopLoop() {
      if (rafId !== null) {
        cancelAnimationFrame(rafId);
        rafId = null;
      }
    }

    resize();
    draw();
    if (reduceMotion) {
      window.addEventListener('resize', () => { resize(); draw(); });
      return;
    }
    ensureLoop();

    if ('IntersectionObserver' in window && hero) {
      const io = new IntersectionObserver((entries) => {
        visible = entries[0].isIntersecting;
        if (visible) ensureLoop();
        else stopLoop();
      }, { threshold: 0.01 });
      io.observe(hero);
    }
    window.addEventListener('resize', () => { resize(); draw(); });
  })();

  /* ------------------------------------------------------------------ */
  /* Model chooser                                                       */
  /* ------------------------------------------------------------------ */

  const recs = {
    single: {
      badge: 'Precision',
      model: 'v6.1',
      why: 'Stay close to a detailed brief, get clean vocal/drum stems, and keep cue/duet handoffs predictable. Set Variety to 0.',
      settings: ['Variety 0', 'Max Mode off for drafts', 'Check last 30 s'],
    },
    explore: {
      badge: 'Range',
      model: 'v6.1-wild',
      why: 'More melodic variation between takes. Use it to hunt a chorus melody or riff, then refine the keeper on v6.1 if you need precision.',
      settings: ['Variety low', 'Audition both takes', 'Expect detours'],
    },
    duet: {
      badge: 'Precision',
      model: 'v6.1',
      why: 'Better bracket-cue and voice-handoff following. Name two contrasting voices in Style, label each section by voice, and leave Vocal Gender unset.',
      settings: ['Vocal Gender unset', 'Per-section voice labels', 'Avoid Covers for role-fit'],
    },
    midi: {
      badge: 'Precision',
      model: 'v6.1',
      why: 'Improved MIDI conditioning. Tell Suno whether to follow your notes exactly or develop a motif; name the instruments in the prompt.',
      settings: ['Simple mode + MIDI', 'State follow-exactly', 'Verify key phrases'],
    },
    fringe: {
      badge: 'Range',
      model: 'v6.1-wild',
      why: 'Trades predictability for texture and fringe-genre range — gritty punk vocals, sparse minimal space, unexpected turns.',
      settings: ['Short concrete cues', 'Keep Style raw', 'Listen for clipping'],
    },
    free: {
      badge: 'Free tier',
      model: 'v6-mini',
      why: 'The only model on the Free plan. Good for quick sketches and auditioning ideas; no commercial rights and lower fidelity than paid models.',
      settings: ['50 credits/day', 'No commercial use', 'Personal projects only'],
    },
  };

  const chooserChips = $('#chooserChips');
  const recCard = $('#recCard');
  if (chooserChips && recCard) {
    const recBadge = $('#recBadge');
    const recModel = $('#recModel');
    const recWhy = $('#recWhy');
    const recSettings = $('#recSettings');
    let swapTimer = null;

    chooserChips.addEventListener('click', (event) => {
      const btn = event.target.closest('.chip');
      if (!btn) return;
      const data = recs[btn.dataset.choice];
      if (!data) return;
      $$('.chip', chooserChips).forEach((c) => c.classList.toggle('active', c === btn));
      recCard.classList.add('swap');
      clearTimeout(swapTimer);
      swapTimer = setTimeout(() => {
        recBadge.textContent = data.badge;
        recModel.textContent = data.model;
        recWhy.textContent = data.why;
        recSettings.innerHTML = data.settings.map((s) => `<span>${s}</span>`).join('');
        recCard.classList.remove('swap');
      }, reduceMotion ? 0 : 160);
    });
  }

  /* ------------------------------------------------------------------ */
  /* Pipeline steps                                                      */
  /* ------------------------------------------------------------------ */

  const pipelineSteps = [
    {
      num: '01', label: 'Brief', tag: 'Mode', title: 'Brief the song',
      summary: 'Choose Simple for a plain-language idea (up to ~3,000 chars), or Custom/Advanced when you want control over lyrics, style, exclusions and sliders. Sounds and Speech live on the same Create page.',
      cost: '0 credits · planning',
      doIt: 'Pick the model, write the job in one sentence, then decide what goes in Style vs. Lyrics.',
      watch: 'Same prompt across v6 and v6.1 is not always the best comparison — re-tune, don’t just re-run.',
    },
    {
      num: '02', label: 'Condition', tag: 'Inputs', title: 'Attach the world',
      summary: 'Add audio (hum, riff, voice memo), images, video, MIDI, a Persona, a Voice or a Custom Model. v6.1 accepts text, audio, images and video in Create.',
      cost: 'Images/video add credit cost',
      doIt: 'Give each attachment a job (“image = atmosphere, audio = chorus melody”) and keep references original.',
      watch: 'MIDI in Create is Simple-mode + desktop; uploads can be falsely flagged as copyrighted.',
    },
    {
      num: '03', label: 'Generate', tag: '10 credits', title: 'Two takes, one click',
      summary: 'A standard Create spends 10 credits and returns two songs. Paid plans run a priority queue (up to 10 concurrent); Free uses a shared queue (4).',
      cost: '10 cr standard · 20 cr Max Mode',
      doIt: 'Set Variety to 0 for engineered Style prompts; leave Max Mode off while exploring.',
      watch: 'Above Variety 0, Suno adjusts/rewrites your style prompt per take.',
    },
    {
      num: '04', label: 'Audition', tag: 'QC', title: 'Judge at matched loudness',
      summary: 'Listen to both takes at the same output level. Score vocal clarity, cue placement, duet ownership, structure, dynamics — and always the final 30 seconds.',
      cost: '0 credits · save your ears',
      doIt: 'Use a checklist; keep both takes until you have a verdict; log the settings.',
      watch: 'Brighter or louder takes win naive A/B tests. End-of-song static and Cover drift are the top remaining complaints.',
    },
    {
      num: '05', label: 'Refine', tag: 'Surgical', title: 'Fix, don’t reroll',
      summary: 'Use Edit Lyrics for word/line changes (web), Replace Section for a weak 10–30 s region, Song Editor for moves/crops/fades, Remaster for mix polish. Covers/Extends are separate transforms.',
      cost: 'Varies · new generation',
      doIt: 'Repair the smallest thing that’s broken; keep the original export untouched.',
      watch: 'Covers can change melody, lyrics or who sings a line. Redo only the ending if it crackles.',
    },
    {
      num: '06', label: 'Stems & Studio', tag: '20–50 credits', title: 'Separate before mixing',
      summary: 'Auto Split gives up to 12 stems for 50 credits; Split from Mix is 20 credits for an instrument + complement. Studio 2.1 (Premier/Platinum) adds Vocal Tune, Actions, Video Tracks and 32-bit/48 kHz export.',
      cost: '50 cr Auto · 20 cr Split from Mix',
      doIt: 'Keep vocal and drum stems; treat bass and guitar as sketches and re-record them.',
      watch: 'Studio needs a desktop browser; no VST/AU; some Actions use credits.',
    },
    {
      num: '07', label: 'Export', tag: 'Download', title: 'Master, then download',
      summary: 'MP3 on all plans (web + mobile); WAV on paid plans (web only); stems/MIDI as available; Studio exports 32-bit/48 kHz WAV, MP3, MIDI and MP4.',
      cost: '1 song = 1 download',
      doIt: 'Archive the WAV master, log model/prompt/settings/date, and master externally for release.',
      watch: 'Raw exports are not streaming-target masters. Removing watermarks or metadata is prohibited.',
    },
  ];

  const stepButtons = $('#stepButtons');
  const stepDetail = $('#stepDetail');
  if (stepButtons && stepDetail) {
    let activeStep = 0;

    function renderStep(index) {
      const s = pipelineSteps[index];
      if (!s) return;
      activeStep = index;
      $$('.step-btn', stepButtons).forEach((b, i) => {
        b.classList.toggle('active', i === index);
        b.setAttribute('aria-selected', i === index ? 'true' : 'false');
      });
      stepDetail.innerHTML = `
        <div class="detail-head">
          <div>
            <div class="detail-kicker">Stage ${s.num} · ${s.tag}</div>
            <h3 class="detail-title">${s.title}</h3>
          </div>
        </div>
        <p class="detail-body">${s.summary}</p>
        <div class="detail-grid">
          <div class="detail-cell"><span class="detail-label">Cost</span><span class="detail-value">${s.cost}</span></div>
          <div class="detail-cell"><span class="detail-label">Do this</span><span class="detail-value">${s.doIt}</span></div>
          <div class="detail-cell detail-watch"><span class="detail-label">Watch out</span><span class="detail-value">${s.watch}</span></div>
        </div>`;
    }

    pipelineSteps.forEach((step, index) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'step-btn' + (index === 0 ? ' active' : '');
      btn.setAttribute('role', 'tab');
      btn.setAttribute('aria-selected', index === 0 ? 'true' : 'false');
      btn.innerHTML = `<span class="step-num">${step.num}</span><span class="step-label">${step.label}</span><span class="step-tag">${step.tag}</span>`;
      btn.addEventListener('click', () => renderStep(index));
      stepButtons.appendChild(btn);
    });
    renderStep(0);
  }

  /* ------------------------------------------------------------------ */
  /* Prompt lab                                                          */
  /* ------------------------------------------------------------------ */

  const presets = [
    {
      id: 'pop', label: 'Precision pop', tag: 'v6.1', desc: 'Clear vocal · synth-pop · section cues',
      meta: ['v6.1', 'Custom', 'Variety 0', '10 cr / 2 takes'],
      style: 'Modern synth-pop, 112 BPM, bright female lead with clear diction and warm midrange, intimate verses opening into an anthemic layered chorus; pulsing analog bass, glassy Juno pads, tight electronic drums, delayed plucks; clean wide stereo mix, nostalgic neon-night mood, original melody',
      exclude: 'autotune, heavy distortion, crowd noise, spoken word, fade out',
      lyrics: '[Intro: glassy synth pad, no drums]\n[Verse 1: close-mic vocal, sparse bass and soft pad]\nStreetlights hum a steady blue\nI keep the engine running, waiting here for you\n[Pre-Chorus: drums enter gradually, vocal more forward]\nEvery red light becomes a metronome\nCounting down the miles until you\'re home\n[Chorus: full band, doubled harmonies, wide and bright]\nHold the night open, don\'t let the signal fade\nWe are only sparks until the dark is stayed\n[Bridge: drums drop out, filtered synth, whispered vocal]\nIf the sun comes up too soon\nLeave one star above the avenue\n[Final Chorus: full band, highest energy, extra high harmony]\nHold the night open, don\'t let the signal fade\n[Outro: sustained pad and single piano note, clean fade]\n[End]',
      why: 'Front-loaded Style; verse → pre-chorus → chorus energy mirrored by matching cues; [End] blocks rambling outros.',
    },
    {
      id: 'duet', label: 'Duet handoffs', tag: 'v6.1', desc: 'Voice labels · shared chorus · no Gender bias',
      meta: ['v6.1', 'Custom', 'Vocal Gender unset', 'Variety 0'],
      style: 'Pop duet, 92 BPM, warm baritone male vocal and airy soprano female vocal with clear diction, call-and-response verses, shared chorus in harmony; electric piano, soft live drums, warm bass, subtle strings; clean modern mix, romantic and bittersweet, original melody',
      exclude: 'autotune, spoken word, heavy rock guitar, choir, crowd noise',
      lyrics: '[Verse 1: Male Vocal, close and restrained]\nI saw the porch light on from halfway down the street\nYou left the door unlocked like you were waiting up for me\n[Pre-Chorus: Female Vocal, drums enter softly]\nI told myself I wouldn\'t call your name across the dark\nBut every step I took rehearsed the quiet in my heart\n[Chorus: Both Vocals, harmony, full band]\nMeet me where the river keeps the lights of every town\nWe can let the morning find us with our shadows on the ground\n[Verse 2: Female Vocal, bass and soft drums]\nYou keep your worries folded like a jacket on the chair\nI keep the rainy weather tangled up inside my hair\n[Bridge: call and response, Male then Female, piano only]\n— Tell me what you\'re afraid of —\n— That the light will go out —\n[Final Chorus: Both Vocals, full band, high harmony on last line]\nMeet me where the river keeps the lights of every town\n[Outro: Both Vocals, soft harmony, electric piano]\nMeet me where the river, meet me where the river\n[End]',
      why: 'Contrasting voices in Style; one owner per section; no single-gender bias; only one shared arrangement to reduce failure modes.',
    },
    {
      id: 'punk', label: 'Punk exploration', tag: 'v6.1-wild', desc: 'Gritty vocal · raw room · 172 BPM',
      meta: ['v6.1-wild', 'Custom', 'Variety 0', 'Check true peak'],
      style: 'Fast punk rock, 172 BPM, gritty raspy male lead vocal, rough live-room energy, distorted rhythm guitars, driving bass, punchy snare, short shout-along chorus; raw minimal production, no gloss, urgent and defiant, original riffs',
      exclude: 'autotune, synth pop, polished pop vocals, long guitar solos, slow tempo',
      lyrics: '[Intro: drums count-in, one distorted guitar riff]\n[Verse 1: shouted lead, full band]\nThe clock is cracked, the window\'s open wide\nI packed the static and I left the rest outside\n[Pre-Chorus: drums build, vocal rises]\nNo more waiting for the lights to turn\nNo more swallowing the words that burn\n[Chorus: full band, shout-along, no layered pop harmonies]\nWe are the noise they tried to bury\nWe are the spark inside the wire\n[Bridge: half-time breakdown, guitar feedback]\nSing it if you\'ve got a reason\nSing it if you\'ve lost the season\n[Final Chorus: full band, fastest feel]\nWe are the noise they tried to bury\nTurn it up and let it catch fire\n[Outro: one held guitar chord, snare hit, clean stop]\n[End]',
      why: 'v6.1-wild is built for fringe genres and grit; raw descriptors beat “polished”; short cues avoid over-direction.',
    },
    {
      id: 'ambient', label: 'Minimal ambient', tag: 'v6.1-wild', desc: 'Instrumental · space between events',
      meta: ['v6.1-wild', 'Instrumental ON', 'Variety 0', 'No vocals'],
      style: 'Minimal experimental ambient, 70 BPM, instrumental, sparse prepared piano, soft analog pads, distant metallic percussion, field-recording room tone; wide space between events, slow evolving texture, quiet dynamics, no drums, no lead melody, no vocals',
      exclude: 'vocals, singing, speech, drums, beat, electric guitar, synth arpeggios, loud climax',
      lyrics: '[Intro: single prepared piano note, long decay]\n[Section A: soft pad enters far left, sparse metallic tick]\n[Section B: piano phrase repeats with more space, low pad swells]\n[Section C: most elements drop out, room tone only]\n[Section D: quiet metallic pulses, slow pad return]\n[Outro: one sustained piano note, natural room decay]\n[End]',
      why: '“No vocals” is reinforced in Style, Exclude and the Instrumental toggle; cues describe density, not melody.',
    },
  ];

  const presetList = $('#presetList');
  const promptCode = $('#promptCode');
  const presetTitle = $('#presetTitle');
  const presetMeta = $('#presetMeta');
  const presetWhy = $('#presetWhy');
  const copyPrompt = $('#copyPrompt');
  let activePreset = 0;

  function presetText(p) {
    return `STYLE\n${p.style}\n\nEXCLUDE\n${p.exclude}\n\nLYRICS\n${p.lyrics}\n\nSETTINGS\n${p.meta.join(' · ')}`;
  }

  function renderPreset(index) {
    const p = presets[index];
    if (!p) return;
    activePreset = index;
    $$('.preset-btn', presetList).forEach((b, i) => {
      b.classList.toggle('active', i === index);
      b.setAttribute('aria-selected', i === index ? 'true' : 'false');
    });
    presetTitle.textContent = p.label;
    presetMeta.innerHTML = p.meta.map((m) => `<span>${m}</span>`).join('');
    presetWhy.textContent = p.why;
    promptCode.textContent = presetText(p);
    promptCode.scrollTop = 0;
  }

  if (presetList && promptCode) {
    presets.forEach((preset, index) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'preset-btn' + (index === 0 ? ' active' : '');
      btn.setAttribute('role', 'tab');
      btn.setAttribute('aria-selected', index === 0 ? 'true' : 'false');
      btn.innerHTML = `<h4>${preset.label} <em>${preset.tag}</em></h4><p>${preset.desc}</p>`;
      btn.addEventListener('click', () => renderPreset(index));
      presetList.appendChild(btn);
    });
    renderPreset(0);
  }

  /* ------------------------------------------------------------------ */
  /* Providers                                                           */
  /* ------------------------------------------------------------------ */

  const providers = [
    {
      id: 'musicapi', name: 'MusicAPI', modelField: 'mv', model: 'sonic-v6-1', wild: 'sonic-v6-1-wild',
      endpoint: 'POST https://api.musicapi.ai/api/v1/sonic/create',
      auth: 'Authorization: Bearer $MUSICAPI_KEY', poll: 'GET /api/v1/sonic/task/{task_id}',
      note: '20 credits per generation; same price as v6; webhook payloads report upstream name chirp-v6.1.',
      code: 'POST https://api.musicapi.ai/api/v1/sonic/create\nAuthorization: Bearer $MUSICAPI_KEY\n\n{\n  "custom_mode": false,\n  "gpt_description_prompt": "warm indie folk song about coming home",\n  "mv": "sonic-v6-1"\n}',
    },
    {
      id: 'ttapi', name: 'TTAPI', modelField: 'mv', model: 'chirp-v6.1', wild: 'chirp-v6.1-wild',
      endpoint: 'POST https://api.ttapi.io/suno/v1/music',
      auth: 'Header TT-API-KEY: $TTAPI_KEY', poll: 'fetch endpoint / hookUrl webhook',
      note: '5 quota ≈ $0.05 per task; max_mode doubles quota; lyrics ≤ 5,000 chars; title ≤ 80.',
      code: 'POST https://api.ttapi.io/suno/v1/music\nHeader TT-API-KEY: $TTAPI_KEY\n\n{\n  "custom": false,\n  "mv": "chirp-v6.1",\n  "gpt_description_prompt": "warm indie folk song about coming home",\n  "audio_format": "mp3"\n}',
    },
    {
      id: 'kie', name: 'Kie.ai', modelField: 'model', model: 'V6_1', wild: 'V6_1_WILD',
      endpoint: 'POST /api/v1/jobs/createTask',
      auth: 'Kie.ai API key', poll: 'job / task API',
      note: '12 credits ≈ $0.06 per request; Max Mode (Custom only) 24 credits ≈ $0.12.',
      code: 'POST /api/v1/jobs/createTask\n\n{\n  "model": "V6_1",\n  "prompt": "warm indie folk song about coming home"\n}',
    },
    {
      id: 'apimart', name: 'APIMart', modelField: 'version', model: 'v6.1', wild: 'v6.1-wild',
      endpoint: 'POST https://api.apimart.ai/v1/music/generations',
      auth: 'Authorization: Bearer $APIMART_API_KEY', poll: 'GET /v1/music/tasks/{task_id}',
      note: '≈ $0.05 per generation (Gold); Max Mode 2×; results kept 72 hours.',
      code: 'POST https://api.apimart.ai/v1/music/generations\nAuthorization: Bearer $APIMART_API_KEY\n\n{\n  "model": "ai-music",\n  "prompt": "Late-night city lo-fi piano with rain",\n  "version": "v6.1",\n  "custom": false\n}',
    },
    {
      id: 'reapi', name: 'reAPI', modelField: 'version', model: 'V6_1', wild: 'V6_1_WILD',
      endpoint: 'POST https://api.reapi.ai/v1/audio/generations',
      auth: 'Authorization: Bearer $REAPI_KEY', poll: 'GET /api/v1/tasks/{id}',
      note: '$0.066 per request (2 tracks); Max Mode $0.132; $0.001 per credit; failed tasks refunded.',
      code: 'POST https://api.reapi.ai/v1/audio/generations\nAuthorization: Bearer $REAPI_KEY\n\n{\n  "model": "suno-music",\n  "version": "V6_1",\n  "custom_mode": false,\n  "prompt": "Late-night neo-soul duet about walking home after rain"\n}',
    },
    {
      id: 'sunoapi', name: 'SunoAPI.org', modelField: 'model', model: 'V6_1', wild: 'V6_1_WILD',
      endpoint: 'POST https://api.sunoapi.org/api/v1/generate',
      auth: 'Authorization: Bearer $SUNOAPI_KEY', poll: 'GET /api/v1/generate/record-info?taskId=...',
      note: 'camelCase fields; files retained 14 days; maxMode 2×; variety 0–4.',
      code: 'POST https://api.sunoapi.org/api/v1/generate\nAuthorization: Bearer $SUNOAPI_KEY\n\n{\n  "prompt": "A peaceful acoustic guitar melody with soft vocals",\n  "customMode": false,\n  "instrumental": false,\n  "model": "V6_1",\n  "callBackUrl": "https://your-server.com/callback"\n}',
    },
    {
      id: 'apixo', name: 'APIXO', modelField: 'input.mode', model: 'V6_1', wild: 'V6_1_WILD',
      endpoint: 'POST https://api.apixo.ai/api/v1/generateTask/suno',
      auth: 'Authorization: Bearer $APIXO_KEY', poll: 'GET /api/v1/statusTask/suno?taskId=...',
      note: 'resultJson is a JSON string containing resultUrls[]; non-custom prompt 1–500 chars in docs.',
      code: 'POST https://api.apixo.ai/api/v1/generateTask/suno\nAuthorization: Bearer $APIXO_KEY\n\n{\n  "request_type": "async",\n  "input": {\n    "mode": "V6_1",\n    "prompt": "upbeat pop song about a summer road trip",\n    "customMode": false,\n    "instrumental": false\n  }\n}',
    },
    {
      id: 'sunoapiio', name: 'Suno-API.io', modelField: 'model', model: 'suno-v6.1', wild: 'suno-v6.1-wild',
      endpoint: 'POST https://www.suno-api.io/api/music/create',
      auth: 'Authorization: Bearer $API_KEY', poll: 'POST /api/music/query',
      note: 'CNY 0.6/run returns 2 tracks; unlimited MP3/WAV downloads; unknown names fall back to suno-v6.1.',
      code: 'POST https://www.suno-api.io/api/music/create\nAuthorization: Bearer $API_KEY\n\n{\n  "description": "an upbeat pop song about summer",\n  "model": "suno-v6.1"\n}',
    },
  ];

  const providerTabs = $('#providerTabs');
  const providerDetail = $('#providerDetail');
  const providerCode = $('#providerCode');
  const copyProvider = $('#copyProvider');
  let activeProvider = 0;

  function renderProvider(index) {
    const p = providers[index];
    if (!p) return;
    activeProvider = index;
    $$('.provider-tab', providerTabs).forEach((b, i) => {
      b.classList.toggle('active', i === index);
      b.setAttribute('aria-selected', i === index ? 'true' : 'false');
    });
    providerDetail.innerHTML = `
      <div class="provider-kv"><span class="k">Model field</span><span class="v"><code>${p.modelField}: "${p.model}"</code></span></div>
      <div class="provider-kv"><span class="k">Wild variant</span><span class="v"><code>${p.wild}</code></span></div>
      <div class="provider-kv"><span class="k">Endpoint</span><span class="v"><code>${p.endpoint}</code></span></div>
      <div class="provider-kv"><span class="k">Auth</span><span class="v"><code>${p.auth}</code></span></div>
      <div class="provider-kv"><span class="k">Poll</span><span class="v"><code>${p.poll}</code></span></div>
      <p class="provider-note">${p.note}</p>`;
    providerCode.textContent = p.code;
    providerCode.scrollTop = 0;
  }

  if (providerTabs && providerDetail && providerCode) {
    providers.forEach((provider, index) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'provider-tab' + (index === 0 ? ' active' : '');
      btn.setAttribute('role', 'tab');
      btn.setAttribute('aria-selected', index === 0 ? 'true' : 'false');
      btn.textContent = provider.name;
      btn.addEventListener('click', () => renderProvider(index));
      providerTabs.appendChild(btn);
    });
    renderProvider(0);
  }

  /* ------------------------------------------------------------------ */
  /* Copy helpers                                                        */
  /* ------------------------------------------------------------------ */

  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 1800);
  }

  async function copyText(text, button) {
    let ok = false;
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
        ok = true;
      }
    } catch (error) { /* fall through */ }
    if (!ok) {
      try {
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.left = '-9999px';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        ok = document.execCommand('copy');
        ta.remove();
      } catch (error) { ok = false; }
    }
    showToast(ok ? 'Copied to clipboard' : 'Copy failed — select the text and copy manually');
    if (ok && button) {
      const original = button.innerHTML;
      button.textContent = 'Copied ✓';
      clearTimeout(button._copyTimer);
      button._copyTimer = setTimeout(() => { button.innerHTML = original; }, 1500);
    }
  }

  if (copyPrompt) {
    copyPrompt.addEventListener('click', () => copyText(presetText(presets[activePreset]), copyPrompt));
  }
  if (copyProvider) {
    copyProvider.addEventListener('click', () => copyText(providers[activeProvider].code, copyProvider));
  }

  /* ------------------------------------------------------------------ */
  /* Credit calculator                                                   */
  /* ------------------------------------------------------------------ */

  const calc = { plan: 'pro', credits: 2500, downloads: 20, draft: 4, max: 2, auto: 1, mix: 1 };
  const calcEls = {
    draft: $('#calcDraft'), max: $('#calcMax'), auto: $('#calcAuto'), mix: $('#calcMix'),
    total: $('#calcTotal'), left: $('#calcLeft'), bar: $('#calcBar'), note: $('#calcNote'),
  };

  function renderCalc() {
    if (!calcEls.total) return;
    calcEls.draft.textContent = calc.draft;
    calcEls.max.textContent = calc.max;
    calcEls.auto.textContent = calc.auto;
    calcEls.mix.textContent = calc.mix;
    const total = calc.draft * 10 + calc.max * 20 + calc.auto * 50 + calc.mix * 20;
    const left = calc.credits - total;
    calcEls.total.textContent = total.toLocaleString('en-US');
    calcEls.left.textContent = left >= 0
      ? `of ${calc.credits.toLocaleString('en-US')} left · ${left.toLocaleString('en-US')} remaining`
      : `${Math.abs(left).toLocaleString('en-US')} over budget`;
    calcEls.bar.style.width = `${Math.min(100, (total / calc.credits) * 100)}%`;
    if (left < 0) {
      calcEls.note.textContent = 'Over monthly credits: paid plans get 50 bonus credits/day after monthly credits run out; top-ups never expire.';
    } else {
      calcEls.note.textContent = 'Rough planning estimate. Image/video references can add cost; top-up credits don’t expire.';
    }
  }

  $$('#planPills .pill-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      $$('#planPills .pill-btn').forEach((b) => b.classList.toggle('active', b === btn));
      calc.plan = btn.dataset.plan;
      calc.credits = Number(btn.dataset.credits);
      calc.downloads = Number(btn.dataset.downloads);
      renderCalc();
    });
  });

  $$('.stepper button').forEach((btn) => {
    btn.addEventListener('click', () => {
      const key = btn.dataset.step;
      const delta = Number(btn.dataset.delta);
      if (!(key in calc)) return;
      calc[key] = Math.max(0, Math.min(99, calc[key] + delta));
      renderCalc();
    });
  });
  renderCalc();

  /* ------------------------------------------------------------------ */
  /* Init                                                                */
  /* ------------------------------------------------------------------ */

  updateScrollUI();
  setActive(0);
  // If page loads with a hash, sync after layout settles.
  if (window.location.hash) {
    const id = window.location.hash.slice(1);
    const idx = slides.findIndex((s) => s.id === id);
    if (idx >= 0) setActive(idx);
  }
})();
