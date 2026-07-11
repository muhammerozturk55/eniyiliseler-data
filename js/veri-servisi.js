window.EnIyiLiselerVeri = (() => {
  const AYAR = {
    kullanici: "GITHUB_KULLANICI_ADINIZ",
    depo: "eniyiliseler-data",
    dal: "main",
    surum: "2026.07.11.1"
  };

  const url = `https://raw.githubusercontent.com/${AYAR.kullanici}/${AYAR.depo}/${AYAR.dal}/data/liseler.json?v=${AYAR.surum}`;
  let onbellek = null;

  async function tumunuGetir() {
    if (onbellek) return onbellek;
    const cevap = await fetch(url);
    if (!cevap.ok) throw new Error(`Veri yüklenemedi: ${cevap.status}`);
    onbellek = await cevap.json();
    return onbellek;
  }

  async function liseler() {
    return (await tumunuGetir()).liseler;
  }

  async function ileGore(il) {
    const veri = await liseler();
    return veri.filter(x => x.il === il);
  }

  async function tureGore(okulTuru) {
    const veri = await liseler();
    return veri.filter(x => x.okul_turu === okulTuru);
  }

  async function okulBul(id) {
    const veri = await liseler();
    return veri.find(x => x.id === id) || null;
  }

  return { tumunuGetir, liseler, ileGore, tureGore, okulBul };
})();