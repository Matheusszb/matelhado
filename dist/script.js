(() => {
  const phone = "5551996607127";
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const header = document.querySelector(".site-header");
  const menuButton = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".main-nav");

  function closeMenu() {
    if (!menuButton || !nav) return;
    menuButton.setAttribute("aria-expanded", "false");
    menuButton.setAttribute("aria-label", "Abrir menu");
    nav.classList.remove("open");
    document.body.classList.remove("menu-open");
  }

  menuButton?.addEventListener("click", () => {
    const isOpen = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!isOpen));
    menuButton.setAttribute("aria-label", isOpen ? "Abrir menu" : "Fechar menu");
    nav?.classList.toggle("open", !isOpen);
    document.body.classList.toggle("menu-open", !isOpen);
  });
  nav?.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeMenu();
  });
  window.addEventListener("resize", () => {
    if (window.innerWidth > 980) closeMenu();
  }, { passive: true });

  let scrollQueued = false;
  function updateScroll() {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const progress = max > 0 ? (window.scrollY / max) * 100 : 0;
    document.documentElement.style.setProperty("--scroll", `${progress}%`);
    header?.classList.toggle("scrolled", window.scrollY > 22);
    scrollQueued = false;
  }
  window.addEventListener("scroll", () => {
    if (!scrollQueued) {
      scrollQueued = true;
      requestAnimationFrame(updateScroll);
    }
  }, { passive: true });
  updateScroll();

  const revealElements = [...document.querySelectorAll("[data-reveal]")];
  if (reduceMotion.matches || !("IntersectionObserver" in window)) {
    revealElements.forEach((element) => element.classList.add("visible"));
  } else {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -40px 0px", threshold: 0.08 });
    revealElements.forEach((element) => observer.observe(element));
  }

  document.querySelectorAll("[data-comparison]").forEach((comparison) => {
    const input = comparison.querySelector('input[type="range"]');
    if (!input) return;
    const update = () => comparison.style.setProperty("--split", `${input.value}%`);
    const updateFromPointer = (event) => {
      const { left, width } = comparison.getBoundingClientRect();
      input.value = String(Math.round(Math.min(100, Math.max(0, ((event.clientX - left) / width) * 100))));
      input.dispatchEvent(new Event("input", { bubbles: true }));
    };
    let activePointer = null;
    comparison.addEventListener("pointerdown", (event) => {
      if (event.pointerType === "mouse" && event.button !== 0) return;
      activePointer = event.pointerId;
      comparison.setPointerCapture(event.pointerId);
      input.focus({ preventScroll: true });
      updateFromPointer(event);
    });
    comparison.addEventListener("pointermove", (event) => {
      if (event.pointerId === activePointer) updateFromPointer(event);
    });
    const stopDragging = (event) => {
      if (event.pointerId !== activePointer) return;
      activePointer = null;
      if (comparison.hasPointerCapture(event.pointerId)) comparison.releasePointerCapture(event.pointerId);
    };
    comparison.addEventListener("pointerup", stopDragging);
    comparison.addEventListener("pointercancel", stopDragging);
    input.addEventListener("input", update);
    input.addEventListener("change", update);
    update();
  });

  const lightbox = document.querySelector("#image-lightbox");
  if (lightbox instanceof HTMLDialogElement) {
    const image = lightbox.querySelector("img");
    document.querySelectorAll("[data-lightbox]").forEach((button) => {
      button.addEventListener("click", () => {
        image.src = button.getAttribute("data-lightbox") || "";
        image.alt = button.getAttribute("data-lightbox-alt") || "Fotografia ampliada";
        lightbox.showModal();
        document.body.classList.add("lightbox-open");
      });
    });
    const close = () => {
      lightbox.close();
      document.body.classList.remove("lightbox-open");
    };
    lightbox.querySelector(".lightbox-close")?.addEventListener("click", close);
    lightbox.addEventListener("click", (event) => {
      if (event.target === lightbox) close();
    });
    lightbox.addEventListener("close", () => document.body.classList.remove("lightbox-open"));
  }

  const form = document.querySelector("#quote-form");
  form?.addEventListener("submit", (event) => {
    event.preventDefault();
    const status = document.querySelector("#form-status");
    form.querySelectorAll('[aria-invalid="true"]').forEach((field) => field.removeAttribute("aria-invalid"));
    const data = new FormData(form);
    const name = String(data.get("name") || "").trim();
    const contact = String(data.get("phone") || "").trim();
    const city = String(data.get("city") || "").trim();
    const service = String(data.get("service") || "").trim();
    const details = String(data.get("details") || "").trim();
    const digits = contact.replace(/\D/g, "");
    const invalid = [];
    if (name.length < 2) invalid.push("name");
    if (digits.length < 10 || digits.length > 13) invalid.push("phone");
    if (city.length < 2) invalid.push("city");
    if (!service) invalid.push("service");
    if (invalid.length) {
      invalid.forEach((key) => form.elements.namedItem(key)?.setAttribute("aria-invalid", "true"));
      status.textContent = "Revise os campos obrigatórios antes de continuar.";
      form.elements.namedItem(invalid[0])?.focus();
      return;
    }
    const message = [
      "Olá! Encontrei a M.A. Telhado Mágico pelo site e gostaria de solicitar um orçamento gratuito.",
      `Nome: ${name}`,
      `Telefone: ${contact}`,
      `Cidade: ${city}`,
      `Serviço desejado: ${service}`,
      details ? `Informações adicionais: ${details}` : "",
    ].filter(Boolean).join("\n");
    const url = `https://wa.me/${phone}?text=${encodeURIComponent(message)}`;
    status.textContent = "Mensagem pronta. O WhatsApp será aberto em outra aba para você revisar e enviar.";
    window.dispatchEvent(new CustomEvent("ma:conversion", { detail: { type: "quote_form", service } }));
    window.open(url, "_blank", "noopener,noreferrer");
  });

  document.querySelectorAll('[data-conversion="whatsapp"]').forEach((link) => {
    link.addEventListener("click", () => {
      window.dispatchEvent(new CustomEvent("ma:conversion", { detail: { type: "whatsapp_click", page: location.pathname } }));
    });
  });
})();
