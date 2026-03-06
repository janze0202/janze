(function () {
    const root = document.documentElement;
    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    function initReveal() {
        const revealTargets = document.querySelectorAll(".reveal");
        if (!revealTargets.length) return;
        revealTargets.forEach((el, index) => {
            const delay = el.dataset.delay || `${Math.min(index * 0.03, 0.24).toFixed(2)}s`;
            el.style.transitionDelay = delay;
        });
        if (prefersReducedMotion || !("IntersectionObserver" in window)) {
            revealTargets.forEach((el) => el.classList.add("is-visible"));
            return;
        }
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.16, rootMargin: "0px 0px -8% 0px" }
        );
        revealTargets.forEach((el) => observer.observe(el));
    }

    function initSliders() {
        if (typeof Swiper === "undefined") return;
        const sliders = document.querySelectorAll(".era-slider");
        sliders.forEach((slider) => {
            new Swiper(slider, {
                slidesPerView: 1,
                loop: true,
                speed: 900,
                spaceBetween: 0,
                effect: "fade",
                fadeEffect: { crossFade: true },
                grabCursor: true,
                pagination: { el: slider.querySelector(".swiper-pagination"), clickable: true },
                navigation: {
                    nextEl: slider.querySelector(".swiper-button-next"),
                    prevEl: slider.querySelector(".swiper-button-prev")
                },
                keyboard: { enabled: true },
                autoplay: prefersReducedMotion ? false : { delay: 4200, disableOnInteraction: false }
            });
        });
    }

    function formatCounterValue(value, decimals, suffix) {
        const numeric = decimals > 0 ? value.toFixed(decimals) : Math.round(value).toString();
        return `${numeric}${suffix}`;
    }

    function animateCounter(el) {
        const target = Number(el.dataset.target || 0);
        const decimals = Number(el.dataset.decimals || 0);
        const suffix = el.dataset.suffix || "";
        if (prefersReducedMotion) {
            el.textContent = formatCounterValue(target, decimals, suffix);
            return;
        }
        const start = performance.now();
        const duration = 1050;
        function tick(now) {
            const progress = Math.min((now - start) / duration, 1);
            const ease = 1 - Math.pow(1 - progress, 3);
            const value = target * ease;
            el.textContent = formatCounterValue(value, decimals, suffix);
            if (progress < 1) requestAnimationFrame(tick);
            else el.textContent = formatCounterValue(target, decimals, suffix);
        }
        requestAnimationFrame(tick);
    }

    function initCounters() {
        const counters = document.querySelectorAll(".counter");
        const trigger = document.querySelector(".section-verified");
        if (!counters.length || !trigger) return;
        let started = false;
        const run = () => {
            if (started) return;
            started = true;
            counters.forEach((counter) => animateCounter(counter));
        };
        if (!("IntersectionObserver" in window)) { run(); return; }
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) { run(); observer.disconnect(); }
                });
            },
            { threshold: 0.25 }
        );
        observer.observe(trigger);
    }

    function initChartAnimation() {
        const chart = document.querySelector(".chart");
        if (!chart) return;
        if (prefersReducedMotion || !("IntersectionObserver" in window)) {
            chart.classList.add("is-animated");
            return;
        }
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) { chart.classList.add("is-animated"); observer.disconnect(); }
                });
            },
            { threshold: 0.3 }
        );
        observer.observe(chart);
    }

    // Matrix animation on scroll
    function initMatrixAnimation() {
        const matrix = document.querySelector(".matrix");
        if (!matrix) return;
        if (prefersReducedMotion || !("IntersectionObserver" in window)) {
            matrix.classList.add("is-animated");
            return;
        }
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) { matrix.classList.add("is-animated"); observer.disconnect(); }
                });
            },
            { threshold: 0.25 }
        );
        observer.observe(matrix);
    }

    function initEraFocus() {
        const eraCards = document.querySelectorAll(".era-card");
        if (!eraCards.length || !("IntersectionObserver" in window)) return;
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting && entry.intersectionRatio > 0.52) {
                        eraCards.forEach((card) => card.classList.remove("is-current"));
                        entry.target.classList.add("is-current");
                    }
                });
            },
            { threshold: [0.52, 0.7] }
        );
        eraCards.forEach((card) => observer.observe(card));
    }

    function initInfoToggles() {
        const toggles = document.querySelectorAll(".info-toggle");
        toggles.forEach((btn) => {
            const panel = btn.nextElementSibling;
            if (!panel || !panel.classList.contains("info-panel")) return;
            const closeBtn = panel.querySelector(".info-panel-close");

            const openModal = () => {
                panel.hidden = false;
                document.body.style.overflow = "hidden";
            };
            const closeModal = () => {
                panel.hidden = true;
                document.body.style.overflow = "";
            };

            btn.addEventListener("click", openModal);
            if (closeBtn) closeBtn.addEventListener("click", closeModal);
            panel.addEventListener("click", (e) => {
                if (e.target === panel) closeModal();
            });
        });

        // Global escape listener
        window.addEventListener("keydown", (e) => {
            if (e.key === "Escape") {
                document.querySelectorAll(".info-panel:not([hidden])").forEach(p => {
                    p.hidden = true;
                    document.body.style.overflow = "";
                });
            }
        });
    }

    function initSimulator() {
        const protrusion = document.getElementById("protrusionRange");
        const speed = document.getElementById("speedRange");
        const protrusionValue = document.getElementById("protrusionValue");
        const speedValue = document.getElementById("speedValue");
        const impactValue = document.getElementById("impactValue");
        const impactFill = document.getElementById("impactFill");
        const impactText = document.getElementById("impactText");
        if (!protrusion || !speed || !impactValue || !impactFill || !impactText) return;

        const getImpactLabel = (value) => {
            if (value <= 25) return "Низкое влияние: форма близка к интегрированной.";
            if (value <= 55) return "Среднее влияние: выступ уже заметен для потока.";
            if (value <= 80) return "Высокое влияние: рекомендуема редукция рельефа.";
            return "Критическое влияние: выступ конфликтует с современными трендами аэродизайна.";
        };

        const getImpactColor = (value) => {
            if (value <= 25) return "#48d3ff";
            if (value <= 55) return "#ff8a34";
            if (value <= 80) return "#ff6f50";
            return "#ff5f8a";
        };

        const update = () => {
            const p = Number(protrusion.value);
            const s = Number(speed.value);
            const impact = Math.round((p / 80) * (s / 160) * 100);
            protrusionValue.textContent = `${p} мм`;
            speedValue.textContent = `${s} км/ч`;
            impactValue.textContent = String(impact);
            impactFill.style.width = `${impact}%`;
            impactText.textContent = getImpactLabel(impact);
            impactText.style.color = getImpactColor(impact);
        };

        protrusion.addEventListener("input", update);
        speed.addEventListener("input", update);
        update();
    }

    function initGalleryFilters() {
        const buttons = document.querySelectorAll(".filter-btn");
        const items = document.querySelectorAll(".gallery-item");
        if (!buttons.length || !items.length) return;

        buttons.forEach((btn) => {
            btn.addEventListener("click", () => {
                const filter = btn.dataset.filter || "all";
                buttons.forEach((b) => b.classList.remove("is-active"));
                btn.classList.add("is-active");
                items.forEach((item) => {
                    const era = item.dataset.era;
                    const visible = filter === "all" || era === filter;
                    item.classList.toggle("is-hidden", !visible);
                });
            });
        });
    }

    function initLightbox() {
        const lightbox = document.getElementById("lightbox");
        const image = lightbox ? lightbox.querySelector(".lightbox-image") : null;
        const caption = lightbox ? lightbox.querySelector(".lightbox-caption") : null;
        const counter = lightbox ? lightbox.querySelector(".lightbox-counter") : null;
        const closeBtn = lightbox ? lightbox.querySelector(".lightbox-close") : null;
        const prevBtn = lightbox ? lightbox.querySelector(".lightbox-prev") : null;
        const nextBtn = lightbox ? lightbox.querySelector(".lightbox-next") : null;
        const openButtons = document.querySelectorAll(".gallery-open");

        if (!lightbox || !image || !caption || !closeBtn || !openButtons.length) return;

        let currentIndex = 0;
        const galleryData = [];

        openButtons.forEach((btn, i) => {
            const img = btn.querySelector("img");
            const figure = btn.closest("figure");
            const text = figure ? figure.querySelector("figcaption") : null;
            galleryData.push({
                src: img ? img.src : "",
                alt: img ? img.alt || "Изображение из галереи" : "",
                caption: text ? text.textContent : ""
            });
        });

        const show = (index) => {
            if (index < 0 || index >= galleryData.length) return;
            currentIndex = index;
            const data = galleryData[index];
            image.src = data.src;
            image.alt = data.alt;
            caption.textContent = data.caption;
            if (counter) counter.textContent = `${index + 1} / ${galleryData.length}`;
        };

        const close = () => {
            lightbox.hidden = true;
            image.src = "";
            image.alt = "";
            caption.textContent = "";
            document.body.style.overflow = "";
        };

        openButtons.forEach((btn, i) => {
            btn.addEventListener("click", () => {
                show(i);
                lightbox.hidden = false;
                document.body.style.overflow = "hidden";
            });
        });

        closeBtn.addEventListener("click", close);
        if (prevBtn) prevBtn.addEventListener("click", () => show((currentIndex - 1 + galleryData.length) % galleryData.length));
        if (nextBtn) nextBtn.addEventListener("click", () => show((currentIndex + 1) % galleryData.length));

        lightbox.addEventListener("click", (event) => {
            if (event.target === lightbox) close();
        });

        window.addEventListener("keydown", (event) => {
            if (lightbox.hidden) return;
            if (event.key === "Escape") close();
            if (event.key === "ArrowLeft") show((currentIndex - 1 + galleryData.length) % galleryData.length);
            if (event.key === "ArrowRight") show((currentIndex + 1) % galleryData.length);
        });
    }

    // Sticky Navigation + Section Progress
    function initStickyNav() {
        const stickyNav = document.getElementById("stickyNav");
        const sectionProgress = document.getElementById("sectionProgress");
        const hero = document.querySelector(".hero");
        if (!stickyNav || !hero) return;

        const navLinks = stickyNav.querySelectorAll("a");
        const progressLinks = sectionProgress ? sectionProgress.querySelectorAll("a") : [];
        const sections = [];

        navLinks.forEach((link) => {
            const id = link.getAttribute("href").replace("#", "");
            const el = document.getElementById(id);
            if (el) sections.push({ id, el });
        });

        let lastScrollY = 0;

        function updateNav() {
            const scrollY = window.scrollY || window.pageYOffset;
            const heroBottom = hero.offsetTop + hero.offsetHeight - 80;

            // Show/hide sticky nav
            if (scrollY > heroBottom) {
                stickyNav.classList.add("is-visible");
                if (sectionProgress) sectionProgress.classList.add("is-visible");
            } else {
                stickyNav.classList.remove("is-visible");
                if (sectionProgress) sectionProgress.classList.remove("is-visible");
            }

            // Track active section
            let activeId = "top";
            const windowH = window.innerHeight;
            for (let i = sections.length - 1; i >= 0; i--) {
                const rect = sections[i].el.getBoundingClientRect();
                if (rect.top <= windowH * 0.35) {
                    activeId = sections[i].id;
                    break;
                }
            }

            navLinks.forEach((link) => {
                const id = link.getAttribute("href").replace("#", "");
                link.classList.toggle("is-active", id === activeId);
            });
            progressLinks.forEach((link) => {
                const id = link.getAttribute("href").replace("#", "");
                link.classList.toggle("is-active", id === activeId);
            });

            lastScrollY = scrollY;
        }

        window.addEventListener("scroll", () => requestAnimationFrame(updateNav), { passive: true });
        updateNav();
    }

    // Card glow tracking (mouse position)
    function initCardGlow() {
        if (prefersReducedMotion) return;
        const cards = document.querySelectorAll(".metric-card");
        cards.forEach((card) => {
            card.addEventListener("mousemove", (e) => {
                const rect = card.getBoundingClientRect();
                const x = ((e.clientX - rect.left) / rect.width) * 100;
                const y = ((e.clientY - rect.top) / rect.height) * 100;
                card.style.setProperty("--mouse-x", `${x}%`);
                card.style.setProperty("--mouse-y", `${y}%`);
            });
        });
    }

    // Tilt effect on cards
    function initTiltEffect() {
        if (prefersReducedMotion) return;
        const tiltCards = document.querySelectorAll(".driver-card, .case-card, .era-card");
        tiltCards.forEach((card) => {
            card.addEventListener("mousemove", (e) => {
                const rect = card.getBoundingClientRect();
                const x = (e.clientX - rect.left) / rect.width - 0.5;
                const y = (e.clientY - rect.top) / rect.height - 0.5;
                const tiltX = y * -4;
                const tiltY = x * 4;
                card.style.transform = `perspective(800px) rotateX(${tiltX}deg) rotateY(${tiltY}deg) translateY(-3px)`;
            });
            card.addEventListener("mouseleave", () => {
                card.style.transform = "";
            });
        });
    }

    function createScrollDynamics() {
        const heroImage = document.querySelector(".hero-media img");
        const timelineSection = document.querySelector(".section-timeline");
        let ticking = false;

        function apply() {
            const scrollTop = window.scrollY || window.pageYOffset;
            const docHeight = Math.max(document.body.scrollHeight, document.documentElement.scrollHeight) - window.innerHeight;
            const progress = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
            root.style.setProperty("--scroll-progress", `${Math.max(0, Math.min(100, progress))}%`);

            if (heroImage && !prefersReducedMotion) {
                const shift = Math.min(scrollTop * 0.13, 78);
                root.style.setProperty("--hero-shift", `${shift}px`);
            }

            if (timelineSection) {
                const rect = timelineSection.getBoundingClientRect();
                const windowHeight = window.innerHeight || document.documentElement.clientHeight;
                const full = rect.height + windowHeight;
                const passed = windowHeight - rect.top;
                const timelineProgress = Math.max(0, Math.min(1, passed / full));
                root.style.setProperty("--timeline-progress", `${timelineProgress * 100}%`);
            }

            ticking = false;
        }

        function requestUpdate() {
            if (!ticking) {
                ticking = true;
                requestAnimationFrame(apply);
            }
        }

        window.addEventListener("scroll", requestUpdate, { passive: true });
        window.addEventListener("resize", requestUpdate);
        apply();
    }

    initReveal();
    initSliders();
    initCounters();
    initChartAnimation();
    initMatrixAnimation();
    initEraFocus();
    initInfoToggles();
    initSimulator();
    initGalleryFilters();
    initLightbox();
    initStickyNav();
    initCardGlow();
    initTiltEffect();
    createScrollDynamics();
})();
