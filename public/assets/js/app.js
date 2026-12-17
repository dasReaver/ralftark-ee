(() => {
  const galleryEl = document.getElementById("gallery");
  const emptyEl = document.getElementById("empty-state");
  const filterBtns = document.querySelectorAll(".filter-btn");
  const yearEl = document.getElementById("year");

  const lightbox = document.getElementById("lightbox");
  const lbImg = document.getElementById("lightbox-img");
  const lbCaption = document.getElementById("lightbox-caption");
  const lbClose = document.getElementById("lightbox-close");
  const lbPrev = document.getElementById("lightbox-prev");
  const lbNext = document.getElementById("lightbox-next");

    // Password protection check for gallery
    if (localStorage.getItem("gallery_unlocked") !== "true") {
      const pwd = prompt("Sisesta parool galerii vaatamiseks:");
      if (pwd === "ajutine200") {
        localStorage.setItem("gallery_unlocked", "true");
      } else {
        alert("Vale parool!");
        window.location.href = "index.html";
        return;
      }
    }

  // Audio Toggle for Video Background & Explicit Playback
  const bgVideo = document.getElementById("bg-video");
  const audioToggle = document.getElementById("audio-toggle");
  if (bgVideo) {
    bgVideo.play().catch((err) => {
      console.log("Autoplay blocked or waiting for interaction:", err);
    });
  }
  if (bgVideo && audioToggle) {
    const iconMuted = audioToggle.querySelector(".icon-muted");
    const iconUnmuted = audioToggle.querySelector(".icon-unmuted");

    audioToggle.addEventListener("click", () => {
      bgVideo.muted = !bgVideo.muted;
      bgVideo.play().catch(() => {});
      if (bgVideo.muted) {
        iconMuted.classList.remove("hidden");
        iconUnmuted.classList.add("hidden");
      } else {
        iconMuted.classList.add("hidden");
        iconUnmuted.classList.remove("hidden");
      }
    });
  }

  let allItems = [];
  let imageItems = [];
  let activeFilter = "all";
  let currentLbIndex = -1;

  function createEl(tag, className, text) {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined && text !== null) el.textContent = text;
    return el;
  }

  function renderTags(tags) {
    if (!Array.isArray(tags) || tags.length === 0) return null;
    const wrap = createEl("div", "tag-list");
    for (const t of tags) {
      wrap.appendChild(createEl("span", "tag", t));
    }
    return wrap;
  }

  function openLightbox(itemId) {
    const idx = imageItems.findIndex((i) => i.id === itemId);
    if (idx === -1) return;
    currentLbIndex = idx;
    updateLightbox();
    lightbox.hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeLightbox() {
    lightbox.hidden = true;
    lbImg.src = "";
    document.body.style.overflow = "";
    currentLbIndex = -1;
  }

  function updateLightbox() {
    if (currentLbIndex < 0 || currentLbIndex >= imageItems.length) return;
    const item = imageItems[currentLbIndex];
    lbImg.src = item.src;
    lbImg.alt = item.title || "";
    const parts = [item.title, item.description, item.date].filter(Boolean);
    lbCaption.textContent = parts.join(" — ");
  }

  function stepLightbox(delta) {
    if (imageItems.length === 0) return;
    currentLbIndex = (currentLbIndex + delta + imageItems.length) % imageItems.length;
    updateLightbox();
  }

  function renderGallery() {
    galleryEl.innerHTML = "";
    const visible = allItems.filter((item) =>
      activeFilter === "all" ? true : item.type === activeFilter
    );

    if (visible.length === 0) {
      emptyEl.hidden = false;
      return;
    }
    emptyEl.hidden = true;

    for (const item of visible) {
      const card = createEl("article", item.type === "audio" ? "card audio-card" : "card");

      if (item.type === "image") {
        const btn = createEl("button", "card-thumb-btn");
        btn.type = "button";
        btn.setAttribute("aria-label", `Ava pilt: ${item.title || item.id}`);
        const img = document.createElement("img");
        img.src = item.thumb || item.src;
        img.alt = item.title || "";
        img.loading = "lazy";
        btn.appendChild(img);
        btn.addEventListener("click", () => openLightbox(item.id));
        card.appendChild(btn);
      }

      const body = createEl("div", "card-body");
      const meta = createEl("div", "card-meta");
      meta.appendChild(createEl("span", "", item.type === "audio" ? "Heli" : "Foto"));
      meta.appendChild(createEl("span", "", item.duration || item.date || ""));
      body.appendChild(meta);

      body.appendChild(createEl("h2", "card-title", item.title || item.id));
      if (item.description) {
        body.appendChild(createEl("p", "card-desc", item.description));
      }

      if (item.type === "audio") {
        const audio = document.createElement("audio");
        audio.className = "audio-player";
        audio.controls = true;
        audio.preload = "metadata";
        audio.src = item.src;
        // Pause other audio players when one starts playing
        audio.addEventListener("play", () => {
          document.querySelectorAll("audio.audio-player").forEach((other) => {
            if (other !== audio && !other.paused) other.pause();
          });
        });
        body.appendChild(audio);
      }

      const tagsEl = renderTags(item.tags);
      if (tagsEl) body.appendChild(tagsEl);

      card.appendChild(body);
      galleryEl.appendChild(card);
    }
  }

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      filterBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      activeFilter = btn.dataset.filter || "all";
      renderGallery();
    });
  });

  lbClose.addEventListener("click", closeLightbox);
  lbPrev.addEventListener("click", () => stepLightbox(-1));
  lbNext.addEventListener("click", () => stepLightbox(1));
  lightbox.addEventListener("click", (e) => {
    if (e.target === lightbox) closeLightbox();
  });

  document.addEventListener("keydown", (e) => {
    if (lightbox.hidden) return;
    if (e.key === "Escape") closeLightbox();
    if (e.key === "ArrowLeft") stepLightbox(-1);
    if (e.key === "ArrowRight") stepLightbox(1);
  });

  fetch("data/media.json")
    .then((res) => {
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    })
    .then((data) => {
      if (data.site) {
        if (data.site.title) document.getElementById("site-title").textContent = data.site.title;
        if (data.site.subtitle) document.getElementById("site-subtitle").textContent = data.site.subtitle;
        if (data.site.email) {
          const link = document.getElementById("contact-link");
          link.textContent = data.site.email;
          link.href = `mailto:${data.site.email}`;
        }
      }
      allItems = Array.isArray(data.items) ? data.items : [];
      imageItems = allItems.filter((i) => i.type === "image");
      renderGallery();
    })
    .catch((err) => {
      console.error("Meedia laadimine ebaõnnestus:", err);
      emptyEl.hidden = false;
    });
})();
