with open('/Users/angaduday/Documents/angaduday-site/index.html', 'r') as f:
    content = f.read()

old = '''  // Click / drag waveform to seek
  const wfCanvas = card._wfCanvas || wrap.querySelector('canvas');
  function seekFromEvent(e) {
    e.preventDefault();
    e.stopPropagation();
    const rect = wfCanvas.getBoundingClientRect();
    const x = e.touches ? e.touches[0].clientX : e.clientX;
    const ratio = Math.min(Math.max((x - rect.left) / rect.width, 0), 1);
    const seek = () => {
      audio.currentTime = ratio * audio.duration;
      if (card._wfDraw) card._wfDraw(ratio);
    };
    if (audio.duration) seek();
    else {
      audio.addEventListener('loadedmetadata', seek, { once: true });
      audio.play().catch(() => {});
    }
  }
  let dragging = false;
  wrap.addEventListener('mousedown', e => { dragging = true; seekFromEvent(e); });
  document.addEventListener('mousemove', e => { if (dragging) seekFromEvent(e); });
  document.addEventListener('mouseup', () => { dragging = false; });
  wrap.addEventListener('touchstart', e => { seekFromEvent(e); });
  wrap.addEventListener('touchmove', e => { seekFromEvent(e); });'''

new = '''  // Click / drag waveform to seek
  const wfCanvas = card._wfCanvas || wrap.querySelector('canvas');
  function seekTo(ratio) {
    ratio = Math.min(Math.max(ratio, 0), 1);
    const doSeek = () => {
      audio.currentTime = ratio * audio.duration;
      if (card._wfDraw) card._wfDraw(ratio);
    };
    if (audio.duration) doSeek();
    else {
      audio.addEventListener('loadedmetadata', doSeek, { once: true });
      audio.play().catch(() => {});
    }
  }
  function ratioFromPointer(e) {
    const rect = wfCanvas.getBoundingClientRect();
    const x = e.touches ? e.touches[0].clientX : e.clientX;
    return (x - rect.left) / rect.width;
  }
  let dragging = false;
  wrap.addEventListener('pointerdown', e => {
    e.preventDefault();
    dragging = true;
    wrap.setPointerCapture(e.pointerId);
    seekTo(ratioFromPointer(e));
  });
  wrap.addEventListener('pointermove', e => {
    if (dragging) seekTo(ratioFromPointer(e));
  });
  wrap.addEventListener('pointerup', e => {
    dragging = false;
    wrap.releasePointerCapture(e.pointerId);
  });
  wrap.addEventListener('pointercancel', () => { dragging = false; });'''

if old in content:
    content = content.replace(old, new)
    with open('/Users/angaduday/Documents/angaduday-site/index.html', 'w') as f:
        f.write(content)
    print("OK: switched to pointer events with capture")
else:
    print("ERROR: old block not found")
    # debug
    import re
    m = re.search(r'// Click.*?waveform to seek', content)
    if m:
        print(f"Found at pos {m.start()}: {content[m.start():m.start()+80]}")
