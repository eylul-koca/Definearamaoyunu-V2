// ── ANA OYUN DÖNGÜSÜ (baslat.py karşılığı) ──

let canvas, ctx;
let oyuncu, harita;
let acilanHazine = 0;
let oyunDevam    = false;
let animFrame    = null;
let modalAcik    = false;

// ── OYUNU BAŞLAT ──
function oyunuBaslat() {
  try {
    const isimInput = document.getElementById('isim-input');
    const isim = isimInput.value.trim();
    if (!isim) {
      isimInput.focus();
      isimInput.style.borderColor = '#c81e1e';
      setTimeout(() => { isimInput.style.borderColor = ''; }, 1000);
      return;
    }

    // Ekran geçişi
    document.getElementById('isim-ekrani').classList.remove('aktif');
    document.getElementById('oyun-ekrani').classList.add('aktif');

    // Nesneleri oluştur
    oyuncu       = new Karakter(isim);
    harita       = new Harita();
    acilanHazine = 0;
    modalAcik    = false;
    zaman        = 0;
    parcaciklar  = [];
    oyunDevam    = true;

    // Canvas bağla
    canvas = document.getElementById('oyun-canvas');
    ctx    = canvas.getContext('2d');

    panelGuncelle(oyuncu, acilanHazine, `Hoş geldin Kaptan ${isim}! Sandıkları bul!`);

    // Klavye dinleyici
    document.addEventListener('keydown', klavyeYonet);

    // Oyun döngüsünü başlat
    oyunDongusu();

  } catch (hata) {
    console.error('Oyun başlatma hatası:', hata);
  }
}

// ── ANA OYUN DÖNGÜSÜ ──
function oyunDongusu() {
  if (!oyunDevam) return;

  zaman++;

  // Canvas temizle ve çiz
  arkaplanCiz(ctx);
  haritaCiz(ctx, harita, oyuncu);
  parcaciklariGuncelleCiz(ctx);

  animFrame = requestAnimationFrame(oyunDongusu);
}

// ── KLAVYE YÖNETİMİ ──
function klavyeYonet(e) {
  if (!oyunDevam) return;

  // Modal açıkken sadece SPACE/Enter kabul et
  if (modalAcik) {
    if (e.code === 'Space' || e.code === 'Enter') {
      e.preventDefault();
      modalKapat();
    }
    return;
  }

  // Hareket
  let yon = null;
  if (e.code === 'ArrowUp')    { yon = 'yukari'; e.preventDefault(); }
  if (e.code === 'ArrowDown')  { yon = 'asagi';  e.preventDefault(); }
  if (e.code === 'ArrowLeft')  { yon = 'sol';    e.preventDefault(); }
  if (e.code === 'ArrowRight') { yon = 'sag';    e.preventDefault(); }
  if (e.code === 'Escape')     { oyunuBitir(false); return; }

  if (yon) {
    const basarili = oyuncu.hareket_et(yon);
    const mesaj = basarili ? 'Hareket edildi...' : 'Haritanın dışına çıkamazsın!';
    panelGuncelle(oyuncu, acilanHazine, mesaj);
  }

  // SPACE ile sandık aç
  if (e.code === 'Space') {
    e.preventDefault();
    sandikAc();
  }
}

// ── SANDIK AÇMA ──
function sandikAc() {
  const [kx, ky] = oyuncu.get_konum();

  if (harita.sandik_var_mi(kx, ky)) {
    const esya = harita.sandik_ac(kx, ky);
    oyuncu.envanter_ekle(esya);

    // Canvas koordinatı (parçacık için)
    const rx = kx * H_BOY + H_BOY / 2;
    const ry = ky * H_BOY + H_BOY / 2;

    if (esya.get_tur() === 'hazine') {
      oyuncu.altin_ekle(esya.get_deger());
      acilanHazine++;
      parcacikPatla(rx, ry, RENKLER.ALTIN, 50);
      parcacikPatla(rx, ry, RENKLER.SARI,  30);
      sandikModalGoster(esya, oyuncu);
    } else {
      oyuncu.can_kaybet(esya.get_hasar());
      parcacikPatla(rx, ry, RENKLER.KIRMIZI,  40);
      parcacikPatla(rx, ry, RENKLER.TURUNCU,  20);
      sandikModalGoster(esya, oyuncu);
    }

    panelGuncelle(oyuncu, acilanHazine, '');

    // Oyun sonu kontrolü
    const sonuc = oyun_bitti_mi(oyuncu, acilanHazine);
    if (sonuc) {
      setTimeout(() => { oyunuBitir(sonuc === 'kazan'); }, 1200);
    }

  } else if (harita.sandik_acildi_mi(kx, ky)) {
    panelGuncelle(oyuncu, acilanHazine, 'Bu sandık zaten açıldı!');
  } else {
    panelGuncelle(oyuncu, acilanHazine, 'Burada sandık yok. Hareket et!');
  }
}

// ── SANDIK MODALİ ──
function sandikModalGoster(esya, karakter) {
  const modal    = document.getElementById('sandik-modal');
  const icerik   = document.getElementById('modal-icerik');
  const baslik   = document.getElementById('modal-baslik');
  const bilgi    = document.getElementById('modal-bilgi');
  const alttxt   = document.getElementById('modal-alttxt');
  const ikon     = document.getElementById('modal-ikon');

  if (esya.get_tur() === 'hazine') {
    icerik.style.borderColor    = RENKLER.ALTIN;
    icerik.style.backgroundColor = '#321f02';
    baslik.textContent  = '🏆 HAZİNE BULDUN!';
    baslik.className    = 'modal-baslik hazine-renk';
    ikon.textContent    = '📦 ➜ 📭';
    bilgi.textContent   = esya.bilgi_ver();
    alttxt.textContent  = `💰 Toplam Altın: ${karakter.get_altin()}`;
  } else {
    icerik.style.borderColor    = RENKLER.KIRMIZI;
    icerik.style.backgroundColor = '#320202';
    baslik.textContent  = '💣 TUZAK!';
    baslik.className    = 'modal-baslik tuzak-renk';
    ikon.textContent    = '📦 ➜ 💥';
    bilgi.textContent   = esya.bilgi_ver();
    alttxt.textContent  = `❤ Kalan Can: ${karakter.get_can()}`;
  }

  modal.classList.remove('gizli');
  modalAcik = true;
}

function modalKapat() {
  document.getElementById('sandik-modal').classList.add('gizli');
  modalAcik = false;
}

// ── OYUN SONU ──
function oyunuBitir(kazandi) {
  oyunDevam = false;
  cancelAnimationFrame(animFrame);
  document.removeEventListener('keydown', klavyeYonet);

  document.getElementById('sandik-modal').classList.add('gizli');

  const modal   = document.getElementById('sonuc-modal');
  const icerik  = document.getElementById('sonuc-icerik');
  const ikon    = document.getElementById('sonuc-ikon');
  const baslik  = document.getElementById('sonuc-baslik');
  const alt     = document.getElementById('sonuc-alt');
  const altin   = document.getElementById('sonuc-altin');

  if (kazandi) {
    icerik.className = 'modal-icerik sonuc-icerik';
    icerik.style.borderColor = RENKLER.ALTIN;
    ikon.textContent    = '⚓';
    baslik.textContent  = 'BÖLÜM TAMAMLANDI!';
    baslik.className    = 'sonuc-baslik kazan';
    alt.textContent     = 'Tüm hazineleri ele geçirdin, Kaptan!';
    altin.textContent   = `💰 Toplam Altın: ${oyuncu.get_altin()}   ❤ Kalan Can: ${oyuncu.get_can()}`;
  } else {
    icerik.className = 'modal-icerik sonuc-icerik kayip';
    icerik.style.borderColor = RENKLER.KIRMIZI;
    ikon.textContent    = '☠';
    baslik.textContent  = 'OYUN BİTTİ';
    baslik.className    = 'sonuc-baslik kayip';
    alt.textContent     = 'Canın tükendi, Kaptan...';
    altin.textContent   = `💰 Topladığın Altın: ${oyuncu.get_altin()}`;
  }

  modal.classList.remove('gizli');

  // R = tekrar, ESC = menü
  document.addEventListener('keydown', function sonucKlavye(e) {
    if (e.code === 'KeyR') {
      document.removeEventListener('keydown', sonucKlavye);
      tekrarOyna();
    } else if (e.code === 'Escape') {
      document.removeEventListener('keydown', sonucKlavye);
      anaMenuye();
    }
  });
}

function tekrarOyna() {
  document.getElementById('sonuc-modal').classList.add('gizli');
  const isim = oyuncu.get_isim();
  document.getElementById('isim-input').value = isim;
  oyunuBaslat();
}

function anaMenuye() {
  document.getElementById('sonuc-modal').classList.add('gizli');
  document.getElementById('oyun-ekrani').classList.remove('aktif');
  document.getElementById('isim-ekrani').classList.add('aktif');
}

// ── ENTER ile başlatma ──
document.addEventListener('DOMContentLoaded', () => {
  document.getElementById('isim-input').addEventListener('keydown', (e) => {
    if (e.code === 'Enter') oyunuBaslat();
  });
});
