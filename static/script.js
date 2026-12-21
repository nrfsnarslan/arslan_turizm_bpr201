const tourList = document.querySelector("#tour-list");
const searchInput = document.querySelector("#tour-search");
const clearSearchButton = document.querySelector("#clear-search");
const resultsCount = document.querySelector("#results-count");
const emptyResults = document.querySelector("#empty-results");
const loadError = document.querySelector("#tour-load-error");
let contentRecords = [];

function formatLira(amount) {
  return `${new Intl.NumberFormat("tr-TR").format(amount)} TL`;
}

function appendDetail(list, label, value) {
  const item = document.createElement("li");
  item.textContent = `${label}: ${value}`;
  list.append(item);
}

function parsePackageDetails(info) {
  const fieldNames = {
    "güzergâh": "route",
    kontenjan: "capacity",
    "yaş sınırı": "ageRange",
    "baz/piyasa ücreti": "basePrice",
    "öğrenci ücreti (%35 indirimli)": "studentPrice",
    "bireysel kampanya": "campaignPrice",
  };
  const details = {};

  for (const part of String(info || "").split("|")) {
    const separator = part.indexOf(":");
    if (separator < 0) continue;

    const label = part.slice(0, separator).trim().toLocaleLowerCase("tr-TR");
    const field = fieldNames[label];
    if (field) details[field] = part.slice(separator + 1).trim();
  }

  const requiredFields = Object.values(fieldNames);
  return requiredFields.every((field) => details[field]) ? details : null;
}

function createContentCard(record, index) {
  const card = document.createElement("article");
  card.className = "tour-card";
  const packageDetails = record.tur_yeri
    ? {
        route: record.tur_yeri,
        capacity: `${record.kontenjan} kişi`,
        ageRange: `${record.min_yas}-${record.max_yas}`,
        basePrice: formatLira(record.baz_fiyat),
        studentPrice: formatLira(record.ogrenci_fiyati),
        campaignPrice: formatLira(record.kampanya_fiyati),
      }
    : parsePackageDetails(record.bilgi);

  const eyebrow = document.createElement("p");
  eyebrow.className = "eyebrow";
  eyebrow.textContent = packageDetails
    ? `Güzergâh ${String(index + 1).padStart(2, "0")}`
    : "Tur paketi";
  card.append(eyebrow);

  const title = document.createElement("h2");
  title.textContent = record.baslik || "";
  card.append(title);

  if (record.aciklama) {
    const description = document.createElement("p");
    description.textContent = record.aciklama;
    card.append(description);
  }

  if (packageDetails) {
    const details = document.createElement("ul");
    details.className = "tour-facts";
    appendDetail(details, "Güzergâh", packageDetails.route);
    appendDetail(details, "Kontenjan", packageDetails.capacity);
    appendDetail(details, "Yaş sınırı", packageDetails.ageRange);
    appendDetail(details, "Baz/piyasa ücreti", packageDetails.basePrice);
    appendDetail(details, "Öğrenci ücreti (%35 indirimli)", packageDetails.studentPrice);
    appendDetail(details, "Bireysel kampanya", packageDetails.campaignPrice);
    card.append(details);
  }

  if (record.bilgi && !packageDetails) {
    const information = document.createElement("p");
    information.textContent = record.bilgi;
    card.append(information);
  }

  return card;
}

function renderContentCards() {
  if (!tourList || !searchInput || !resultsCount || !emptyResults) return;

  const query = searchInput.value.trim().toLocaleLowerCase("tr-TR");
  const filteredRecords = contentRecords.filter((record) =>
    String(record.baslik || "").toLocaleLowerCase("tr-TR").includes(query),
  );

  tourList.replaceChildren(
    ...filteredRecords.map((record, index) => createContentCard(record, index)),
  );
  resultsCount.textContent = `${filteredRecords.length} / ${contentRecords.length} tur paketi listeleniyor.`;
  emptyResults.hidden = filteredRecords.length > 0;
  if (filteredRecords.length === 0) {
    emptyResults.textContent = query
      ? "Aramanızla eşleşen tur paketi bulunamadı."
      : "Şu anda listelenecek tur paketi bulunmuyor.";
  }
}

async function loadContentRecords() {
  if (!tourList || !resultsCount || !loadError) return;

  try {
    const response = await fetch("/api/icerikler", {
      headers: { Accept: "application/json" },
    });
    if (!response.ok) {
      throw new Error("Tur listesi şu anda görüntülenemiyor.");
    }

    const records = await response.json();
    if (!Array.isArray(records)) {
      throw new Error("Tur listesi şu anda görüntülenemiyor.");
    }

    contentRecords = records;
    renderContentCards();
  } catch (error) {
    console.error("Tur listesi yüklenemedi:", error);
    loadError.textContent = "Turlarımıza şu anda ulaşılamıyor. Lütfen biraz sonra yeniden deneyin.";
    loadError.hidden = false;
    resultsCount.textContent = "Tur listesi şu anda görüntülenemiyor.";
  }
}

searchInput?.addEventListener("input", renderContentCards);

clearSearchButton?.addEventListener("click", () => {
  if (!searchInput) return;
  searchInput.value = "";
  renderContentCards();
  searchInput.focus();
});

if (tourList) {
  loadContentRecords();
}

const contentForm = document.querySelector("#content-form");
const formStatus = document.querySelector("#form-status");

contentForm?.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!formStatus) return;

  const formData = new FormData(contentForm);
  const baslik = String(formData.get("baslik") || "").trim();
  if (!baslik) {
    formStatus.className = "message message-error";
    formStatus.textContent = "Tur paketi başlığı boş bırakılamaz.";
    contentForm.elements.baslik.focus();
    return;
  }

  const submitButton = contentForm.querySelector('button[type="submit"]');
  if (submitButton) submitButton.disabled = true;
  formStatus.className = "message";
  formStatus.textContent = "Tur paketi listenize ekleniyor...";

  try {
    const response = await fetch(contentForm.action, {
      method: "POST",
      headers: {
        Accept: "application/json",
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        baslik,
        aciklama: String(formData.get("aciklama") || "").trim(),
        bilgi: String(formData.get("bilgi") || "").trim(),
      }),
    });
    const result = await response.json();
    if (!response.ok) {
      throw new Error(
        result.error === "Başlık boş bırakılamaz."
          ? "Tur paketi başlığı boş bırakılamaz."
          : "Tur paketi eklenemedi. Lütfen tekrar deneyin.",
      );
    }

    contentForm.reset();
    formStatus.className = "message message-success";
    formStatus.textContent = "Tur paketi Arslan Turizm listesine eklendi.";
  } catch (error) {
    console.error("Tur paketi eklenemedi:", error);
    formStatus.className = "message message-error";
    formStatus.textContent = "Tur paketi eklenemedi. Lütfen tekrar deneyin.";
  } finally {
    if (submitButton) submitButton.disabled = false;
  }
});
