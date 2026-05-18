function openVideo() {
    var iframe = document.getElementById("videoFrame");
    iframe.src = "https://www.youtube.com/embed/oAduGUWEBVQ?autoplay=1"; 
    document.getElementById("videoPopup").style.display = "flex";
}

function closeVideo() {
    var iframe = document.getElementById("videoFrame");
    iframe.src = ""; // stop video
    document.getElementById("videoPopup").style.display = "none";
}









































document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    if (!form) return;

    form.addEventListener("submit", function (e) {

        const name = form.querySelector("input[name='name']").value.trim();
        const email = form.querySelector("input[name='email']").value.trim();
        const phone = form.querySelector("input[name='phone']").value.trim();
        const subject = form.querySelector("input[name='subject']").value.trim();
        const message = form.querySelector("textarea[name='message']").value.trim();

        // Basic validation
        if (!name || !email || !phone || !subject || !message) {
            e.preventDefault();
            alert("⚠️ Please fill in all fields.");
            return;
        }

        // Email validation
        const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailPattern.test(email)) {
            e.preventDefault();
            alert("⚠️ Please enter a valid email address.");
            return;
        }

        // Phone validation (India)
        if (phone.length < 10) {
            e.preventDefault();
            alert("⚠️ Please enter a valid phone number.");
            return;
        }

        // Button loading state
        const submitBtn = form.querySelector("button[type='submit']");
        submitBtn.innerText = "Sending...";
        submitBtn.disabled = true;

        // Let Django handle submit normally
    });

});













































// 1️⃣ Set current year dynamically (if needed in footer)
const yearEl = document.getElementById('year');
if (yearEl) {
    yearEl.textContent = new Date().getFullYear();
}

// 2️⃣ Make Bootstrap navbar toggler icon visible
document.querySelectorAll('.navbar-toggler-icon').forEach(el => {
    el.style.backgroundImage = "none";
    el.innerHTML = '<i class="bi bi-list" style="font-size:1.25rem;color:#fff"></i>';
});

// 3️⃣ FAQ: Only one open at a time
document.querySelectorAll('details').forEach((detail) => {
    detail.addEventListener('toggle', () => {
        if (detail.open) {
            document.querySelectorAll('details').forEach(d => {
                if (d !== detail) d.removeAttribute('open');
            });
        }
    });
});

// 4️⃣ Optional: Auto-scrolling carousel for services (loop)
const track = document.querySelector('.carousel-track');
if(track){
    let scrollAmount = 0;
    const speed = 1; // pixels per frame
    function scrollCarousel() {
        scrollAmount += speed;
        if(scrollAmount >= track.scrollWidth / 2) scrollAmount = 0; // loop
        track.style.transform = `translateX(-${scrollAmount}px)`;
        requestAnimationFrame(scrollCarousel);
    }
    scrollCarousel();
}


















document.addEventListener("DOMContentLoaded", function() {
    console.log("Doctors page loaded");
    // Add JS interactions if needed
});












































































































































