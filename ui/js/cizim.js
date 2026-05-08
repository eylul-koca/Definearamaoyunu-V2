// ── ÇİZİM FONKSİYONLARI (cizim.py karşılığı) ──

let parcaciklar = [];
let zaman = 0;

// ── ARKA PLAN ──
function arkaplanCiz(ctx) {
  ctx.fillStyle = RENKLER.KOYU_DENIZ;
  ctx.fillRect(0, 0, CANVAS_EN, CANVAS_BOY);

  // Dalga çizgileri
  ctx.strokeStyle = 'rgba(8,40,70,0.5)';
  ctx.lineWidth = 1;
  const ofset = Math.sin(zaman * 0.03) * 4;
  for (let i = 0; i < CANVAS_BOY; i += 40) {
    ctx.beginPath();
    ctx.moveTo(0, i + ofset);
    ctx.lineTo(CANVAS_EN, i + ofset);
    ctx.stroke();
  }
}

// ── HARİTA ──
function haritaCiz(ctx, harita, karakter) {
  const [kx, ky] = karakter.get_konum();

  for (let y = 0; y < IZGARA; y++) {
    for (let x = 0; x < IZGARA; x++) {
      const rx = x * H_BOY + 4;
      const ry = y * H_BOY + 4;
      const w  = H_BOY - 8;
      const h  = H_BOY - 8;

      // Zemin
      ctx.fillStyle = (x + y) % 2 === 0 ? RENKLER.ZEMIN_A : RENKLER.ZEMIN_B;
      yuvarlakRect(ctx, rx, ry, w, h, 8);
      ctx.fill();

      if (x === kx && y === ky) {
        // Oyuncu konumu - parlayan mavi
        const parlaklik = Math.abs(Math.sin(zaman * 0.08));
        const r = Math.round(20 + parlaklik * 60);
        const g = Math.round(80 + parlaklik * 80);
        const b = Math.round(150 + parlaklik * 90);
        ctx.fillStyle = `rgb(${r},${g},${b})`;
        yuvarlakRect(ctx, rx, ry, w, h, 8);
        ctx.fill();
        // Korsan bayrağı emojisi
        emojiCiz(ctx, '🏴‍☠️', rx + w/2, ry + h/2 + 6, 28);

      } else if (harita.sandik_acildi_mi(x, y)) {
        // Açılmış sandık
        ctx.fillStyle = RENKLER.ACILDI;
        yuvarlakRect(ctx, rx, ry, w, h, 8);
        ctx.fill();
        emojiCiz(ctx, '📭', rx + w/2, ry + h/2 + 6, 26);

      } else if (harita.sandik_var_mi(x, y)) {
        // Kapalı sandık - hafif sallanma
        const salla = Math.sin(zaman * 0.15 + x * y) * 1.5;
        ctx.fillStyle = RENKLER.SANDIK;
        yuvarlakRect(ctx, rx + salla, ry, w, h, 8);
        ctx.fill();
        ctx.strokeStyle = RENKLER.SANDIK_KENAR;
        ctx.lineWidth = 2;
        yuvarlakRect(ctx, rx + salla, ry, w, h, 8);
        ctx.stroke();
        emojiCiz(ctx, '📦', rx + w/2, ry + h/2 + 6, 28);
      }

      // Hücre kenar çizgisi
      ctx.strokeStyle = 'rgba(10,30,15,0.5)';
      ctx.lineWidth = 1;
      yuvarlakRect(ctx, rx, ry, w, h, 8);
      ctx.stroke();
    }
  }
}

// ── PARÇACİKLAR ──
function parcacikPatla(x, y, renkHex, sayi) {
  const rgb = hexToRgb(renkHex);
  for (let i = 0; i < sayi; i++) {
    const aci  = Math.random() * Math.PI * 2;
    const hiz  = Math.random() * 5 + 2;
    const hizX = Math.cos(aci) * hiz;
    const hizY = Math.sin(aci) * hiz - Math.random() * 4;
    const omur = Math.floor(Math.random() * 25) + 25;
    const boyut = Math.random() * 5 + 3;
    parcaciklar.push(new Parcacik(x, y, rgb, hizX, hizY, omur, boyut));
  }
}

function parcaciklariGuncelleCiz(ctx) {
  for (let i = parcaciklar.length - 1; i >= 0; i--) {
    parcaciklar[i].guncelle();
    parcaciklar[i].ciz(ctx);
    if (parcaciklar[i].oldu_mu()) parcaciklar.splice(i, 1);
  }
}

// ── YARDIMCI ──
function yuvarlakRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.lineTo(x + w - r, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + r);
  ctx.lineTo(x + w, y + h - r);
  ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  ctx.lineTo(x + r, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - r);
  ctx.lineTo(x, y + r);
  ctx.quadraticCurveTo(x, y, x + r, y);
  ctx.closePath();
}

function emojiCiz(ctx, emoji, cx, cy, boyut) {
  ctx.font = `${boyut}px serif`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(emoji, cx, cy);
}
