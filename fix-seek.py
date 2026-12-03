import re

with open('/sessions/rcw-01kmcbdgdpgbuxhvdejqnvuo/mnt/angaduday-site/index.html', 'r') as f:
    content = f.read()

old = '''  // Click waveform to seek
  wrap.addEventListener('click', e => {
    const rect = wrap.getBoundingClientRect();
    const ratio = Math.min(Math.max((e.clientX - rect.left) / rect.width, 0), 1);
    const seek = () => {
      audio.currentTime = ratio * audio.duration;
      if (card._wfDraw) card._wfDraw(ratio);
    };
    if (audio.duration) seek();
    else {
      audio.addEventListener('loadedmetadata', seek, { once: true });
      audio.play().catch(() => {});
    }
  });'''

new = '''  // Click / drag waveform to seek
  function seekFromEvent(e) {
    const rect = wrap.getBoundingClientRect();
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
  wrap.addEventListener('touchstart', e => { seekFromEvent(e); }, { passive: true });
  wrap.addEventListener('touchmove', e => { seekFromEvent(e); }, { passive: true });'''

if old in content:
    content = content.replace(old, new)
    with open('/sessions/rcw-01kmcbdgdpgbuxhvdejqnvuo/mnt/angaduday-site/index.html', 'w') as f:
        f.write(content)
    print("Fixed seek handler")
else:
    print("ERROR: could not find old seek block")
