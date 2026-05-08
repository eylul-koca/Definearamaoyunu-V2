// ── SINIFLAR (siniflar.py karşılığı) ──
// OOP: Kalıtım, Encapsulation, Polimorfizm

// ── Temel Eşya Sınıfı ──
class Esya {
  #isim; #tur; #deger; #renk;

  constructor(isim, tur, deger, renk) {
    this.#isim  = isim;
    this.#tur   = tur;
    this.#deger = deger;
    this.#renk  = renk;
  }

  get_isim()  { return this.#isim; }
  get_tur()   { return this.#tur; }
  get_deger() { return this.#deger; }
  get_renk()  { return this.#renk; }
}

// ── Hazine Sınıfı (Esya'dan kalıtım) ──
class Hazine extends Esya {
  #sembol;

  constructor(isim, deger, sembol) {
    super(isim, 'hazine', deger, RENKLER.SARI);
    this.#sembol = sembol;
  }

  get_sembol() { return this.#sembol; }

  // Polimorfizm: bilgi_ver() Hazine için farklı davranır
  bilgi_ver() {
    return `${this.#sembol} ${this.get_isim()} (+${this.get_deger()} altın)`;
  }
}

// ── Tuzak Sınıfı (Esya'dan kalıtım) ──
class Tuzak extends Esya {
  #hasar; #sembol;

  constructor(isim, hasar, sembol) {
    super(isim, 'tuzak', hasar, RENKLER.KIRMIZI);
    this.#hasar  = hasar;
    this.#sembol = sembol;
  }

  get_hasar()  { return this.#hasar; }
  get_sembol() { return this.#sembol; }

  // Polimorfizm: bilgi_ver() Tuzak için farklı davranır
  bilgi_ver() {
    return `${this.#sembol} ${this.get_isim()} (-${this.#hasar} can)`;
  }
}

// ── Karakter Sınıfı ──
class Karakter {
  #isim; #can; #altin; #konum; #envanter;

  constructor(isim) {
    this.#isim     = isim;
    this.#can      = 100;
    this.#altin    = 0;
    this.#konum    = [0, 0];
    this.#envanter = [];
  }

  get_isim()     { return this.#isim; }
  get_can()      { return this.#can; }
  get_altin()    { return this.#altin; }
  get_konum()    { return [...this.#konum]; }
  get_envanter() { return this.#envanter; }

  altin_ekle(miktar)  { this.#altin += miktar; }
  envanter_ekle(esya) { this.#envanter.push(esya); }

  can_kaybet(miktar) {
    this.#can -= miktar;
    if (this.#can < 0) this.#can = 0;
  }

  // Hata yönetimi: sınır kontrolü try-catch ile
  hareket_et(yon) {
    try {
      let [x, y] = this.#konum;
      if (yon === 'yukari') y--;
      else if (yon === 'asagi') y++;
      else if (yon === 'sol')   x--;
      else if (yon === 'sag')   x++;

      if (x >= 0 && x < IZGARA && y >= 0 && y < IZGARA) {
        this.#konum = [x, y];
        return true;
      }
      return false;
    } catch (hata) {
      console.error('Hareket hatası:', hata);
      return false;
    }
  }
}

// ── Harita Sınıfı ──
class Harita {
  #sandiklar; #acildi;

  constructor() {
    this.#sandiklar = new Map();
    this.#acildi    = new Set();

    const hazineler = [
      new Hazine('Altın Kupa',       200, '🏆'),
      new Hazine('Elmas Kolye',       350, '💎'),
      new Hazine('Antik Yüzük',       150, '💍'),
      new Hazine('Altın Sikke',       100, '🪙'),
      new Hazine('Mücevher Taşı',     500, '💠'),
      new Hazine('Korsan Hazinesi',   999, '☠️'),
    ];
    const tuzaklar = [
      new Tuzak('Patlayan Bomba', 35, '💣'),
      new Tuzak('Zehirli Ok',     20, '🏹'),
      new Tuzak('Korsan Tuzağı',  25, '⚙️'),
      new Tuzak('Lanetli Sandık', 40, '🔮'),
    ];

    // Tüm konumları oluştur, başlangıç noktasını çıkar
    const tumKonumlar = [];
    for (let x = 0; x < IZGARA; x++)
      for (let y = 0; y < IZGARA; y++)
        if (!(x === 0 && y === 0))
          tumKonumlar.push([x, y]);

    // Rastgele TOPLAM_SANDIK kadar konum seç
    const secilen = rastgeleSecim(tumKonumlar, TOPLAM_SANDIK);

    // İçerikleri karıştır ve yerleştir
    const icerikler = karistir([...hazineler, ...tuzaklar]);
    secilen.forEach(([x, y], i) => {
      this.#sandiklar.set(`${x},${y}`, icerikler[i]);
    });
  }

  sandik_var_mi(x, y) {
    const key = `${x},${y}`;
    return this.#sandiklar.has(key) && !this.#acildi.has(key);
  }

  sandik_acildi_mi(x, y) {
    return this.#acildi.has(`${x},${y}`);
  }

  sandik_ac(x, y) {
    const key = `${x},${y}`;
    if (this.#sandiklar.has(key) && !this.#acildi.has(key)) {
      this.#acildi.add(key);
      return this.#sandiklar.get(key);
    }
    return null;
  }

  // Canvas çizimi için sandık bilgisi ver
  get_sandiklar() { return this.#sandiklar; }
  get_acildi()    { return this.#acildi; }
}

// ── Parçacık Sınıfı ──
class Parcacik {
  constructor(x, y, renk, hizX, hizY, omur, boyut) {
    this.x       = x;
    this.y       = y;
    this.renk    = renk;
    this.hizX    = hizX;
    this.hizY    = hizY;
    this.omur    = omur;
    this.maksOmur = omur;
    this.boyut   = boyut;
  }

  guncelle() {
    this.x    += this.hizX;
    this.y    += this.hizY;
    this.hizY += 0.15;   // yerçekimi
    this.omur--;
  }

  ciz(ctx) {
    const oran = this.omur / this.maksOmur;
    const r = parseInt(this.renk.r * oran);
    const g = parseInt(this.renk.g * oran);
    const b = parseInt(this.renk.b * oran);
    const boyut = Math.max(1, this.boyut * oran);
    ctx.beginPath();
    ctx.arc(this.x, this.y, boyut, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(${r},${g},${b},${oran})`;
    ctx.fill();
  }

  oldu_mu() { return this.omur <= 0; }
}
