/* ---------------------------------------------------------
   Smooth Scroll Reveal Animations
--------------------------------------------------------- */
document.addEventListener("DOMContentLoaded", () => {
    const revealElements = document.querySelectorAll(".reveal");

    const revealOnScroll = () => {
        for (let el of revealElements) {
            const elementTop = el.getBoundingClientRect().top;
            const windowHeight = window.innerHeight;

            if (elementTop < windowHeight - 50) {
                el.classList.add("fade-in");
            }
        }
    };

    // Run on load & scroll
    revealOnScroll();
    window.addEventListener("scroll", revealOnScroll);
});


/* ---------------------------------------------------------
   Navbar Scroll Shadow (elevates navbar when scrolling)
--------------------------------------------------------- */
const navbar = document.querySelector("header");

window.addEventListener("scroll", () => {
    if (window.scrollY > 20) {
        navbar.classList.add("shadow-lg");
    } else {
        navbar.classList.remove("shadow-lg");
    }
});


/* ---------------------------------------------------------
   Smooth Scroll for Anchor Links
--------------------------------------------------------- */
document.querySelectorAll("a[href^='#']").forEach(anchor => {
    anchor.addEventListener("click", function (e) {
        e.preventDefault();
        const targetID = this.getAttribute("href");
        const targetEl = document.querySelector(targetID);

        if (targetEl) {
            window.scrollTo({
                top: targetEl.offsetTop - 80,
                behavior: "smooth"
            });
        }
    });
});


/* ---------------------------------------------------------
   Card Hover Lift Effect (Optional)
--------------------------------------------------------- */
document.querySelectorAll(".hover-card").forEach(card => {
    card.addEventListener("mouseover", () => {
        card.style.transform = "translateY(-6px)";
        card.style.transition = "0.3s ease";
    });
    card.addEventListener("mouseout", () => {
        card.style.transform = "translateY(0)";
    });
});


/* ---------------------------------------------------------
   Mobile Navbar Toggle (If needed later)
--------------------------------------------------------- */
// Uncomment if you add mobile menu icon

// const menuBtn = document.querySelector("#mobile-menu-btn");
// const mobileMenu = document.querySelector("#mobile-menu");

// if (menuBtn) {
//     menuBtn.addEventListener("click", () => {
//         mobileMenu.classList.toggle("hidden");
//     });
// }
