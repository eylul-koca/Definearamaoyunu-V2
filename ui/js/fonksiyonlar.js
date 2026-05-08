// ── YARDIMCI FONKSİYONLAR (fonksiyonlar.py karşılığı) ──

// Fisher-Yates karıştırma
function karistir(dizi) {
  const arr = [...dizi];
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

// Diziden n adet rastgele seçim
function rastgeleSecim(dizi, n) {
  return karistir(dizi).slice(0, n);
}

// Hex rengi RGB objesine çevir (parçacık için)
function hexToRgb(hex) {
  const r = parseInt(hex.slice(1,3), 16);
  const g = parseInt(hex.slice(3,5), 16);
  const b = parseInt(hex.slice(5,7), 16);
  return { r, g, b };
}

// Skoru hesapla
function skoru_hesapla(karakter) {
  let toplam = 0;
  try {
    for (const esya of karakter.get_envanter()) {
      toplam += esya.get_deger();
    }
  } catch (hata) {
    console.error('Skor hesaplama hatası:', hata);
  }
  return toplam;
}

// Oyun bitti mi kontrolü
function oyun_bitti_mi(karakter, acilanHazine) {
  if (karakter.get_can() <= 0)         return 'kayip';
  if (acilanHazine >= HEDEF_HAZINE)    return 'kazan';
  return null;
}

// Bilgi panelini güncelle
function panelGuncelle(karakter, acilanHazine, mesaj) {
  document.getElementById('p-isim').textContent  = karakter.get_isim();
  document.getElementById('p-altin').textContent = karakter.get_altin();
  document.getElementById('p-hazine').textContent = `${acilanHazine} / ${HEDEF_HAZINE}`;
  document.getElementById('mesaj-kutu').textContent = mesaj;

  const can = karakter.get_can();
  document.getElementById('p-can').textContent = `${can} / 100`;
  const canBar = document.getElementById('can-bar');
  canBar.style.width = `${can}%`;
  if (can > 50)      canBar.style.background = '#1ea03c';
  else if (can > 25) canBar.style.background = '#dc6e00';
  else               canBar.style.background = '#c81e1e';

  const hazineBar = document.getElementById('hazine-bar');
  hazineBar.style.width = `${(acilanHazine / HEDEF_HAZINE) * 100}%`;

  // Envanter listesi
  const liste = document.getElementById('envanter-liste');
  liste.innerHTML = '';
  const envanter = karakter.get_envanter();
  const gosterilecek = envanter.slice(-10);
  for (const esya of gosterilecek) {
    const li = document.createElement('li');
    li.textContent = esya.bilgi_ver();
    li.className = esya.get_tur() === 'hazine' ? 'hazine-esya' : 'tuzak-esya';
    liste.appendChild(li);
  }
}
