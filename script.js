/**
 * Project: World Heritage Sites Explorer
 * File: script.js
 * Description: Clean, beginner-friendly Vanilla JavaScript for:
 *  1. Live Search by Site Name
 *  2. Category Filter (Cultural / Natural / Mixed)
 *  3. Dark Mode / Light Mode Switcher
 *  4. Form Validation with Feedback Message
 *  5. Back to Top Smooth Scrolling
 *  6. XML Asynchronous Data Loader (DOMParser)
 */

document.addEventListener("DOMContentLoaded", function () {
  // 1. Initialize Dark Mode Switcher
  initTheme();

  // 2. Initialize Back to Top Button
  initBackToTop();

  // 3. Initialize Search and Filter on Sites Page
  initSearchAndFilter();

  // 4. Initialize Contact Form Validation on Contact Page
  initFormValidation();

  // 5. Initialize XML Loader
  initXmlLoader();
});

/* ==========================================================
   Feature 1: Dark Mode / Light Mode Switcher
   ========================================================== */
function initTheme() {
  const themeBtn = document.getElementById("themeToggleBtn");
  if (!themeBtn) return;

  // Check saved theme in localStorage or default to 'light'
  const savedTheme = localStorage.getItem("heritage_theme") || "light";
  document.documentElement.setAttribute("data-theme", savedTheme);
  updateThemeButton(savedTheme);

  // Toggle theme on button click
  themeBtn.addEventListener("click", function () {
    const currentTheme = document.documentElement.getAttribute("data-theme");
    const newTheme = currentTheme === "dark" ? "light" : "dark";

    document.documentElement.setAttribute("data-theme", newTheme);
    localStorage.setItem("heritage_theme", newTheme);
    updateThemeButton(newTheme);
  });

  function updateThemeButton(theme) {
    if (theme === "dark") {
      themeBtn.textContent = "☀️ Light Mode";
    } else {
      themeBtn.textContent = "🌙 Dark Mode";
    }
  }
}

/* ==========================================================
   Feature 2: Back to Top Button
   ========================================================== */
function initBackToTop() {
  const topBtn = document.getElementById("backToTopBtn");
  if (!topBtn) return;

  // Show button when user scrolls down 250px
  window.addEventListener("scroll", function () {
    if (window.scrollY > 250) {
      topBtn.style.display = "block";
    } else {
      topBtn.style.display = "none";
    }
  });

  // Smooth scroll back to top when clicked
  topBtn.addEventListener("click", function () {
    window.scrollTo({
      top: 0,
      behavior: "smooth"
    });
  });
}

/* ==========================================================
   Feature 3: Live Search and Category Filter (Sites Page)
   ========================================================== */
function initSearchAndFilter() {
  const searchInput = document.getElementById("siteSearchInput");
  const categorySelect = document.getElementById("categoryFilterSelect");
  const cards = document.querySelectorAll(".site-card");
  const resultCount = document.getElementById("resultCountText");

  if (!cards.length) return;

  function filterSites() {
    const query = searchInput ? searchInput.value.trim().toLowerCase() : "";
    const selectedCategory = categorySelect ? categorySelect.value : "All";
    let visibleCount = 0;

    cards.forEach(function (card) {
      const siteName = (card.getAttribute("data-name") || "").toLowerCase();
      const siteCategory = card.getAttribute("data-category") || "";

      const matchesSearch = siteName.includes(query);
      const matchesCategory = selectedCategory === "All" || siteCategory === selectedCategory;

      if (matchesSearch && matchesCategory) {
        card.style.display = "flex";
        visibleCount++;
      } else {
        card.style.display = "none";
      }
    });

    if (resultCount) {
      resultCount.textContent = "Showing " + visibleCount + " of " + cards.length + " Heritage Sites";
    }
  }

  if (searchInput) {
    searchInput.addEventListener("input", filterSites);
  }

  if (categorySelect) {
    categorySelect.addEventListener("change", filterSites);
  }
}

/* ==========================================================
   Feature 4: Contact / Feedback Form Validation (Contact Page)
   ========================================================== */
function initFormValidation() {
  const feedbackForm = document.getElementById("feedbackForm");
  if (!feedbackForm) return;

  feedbackForm.addEventListener("submit", function (e) {
    e.preventDefault(); // Prevent default page refresh

    const nameInput = document.getElementById("nameInput");
    const emailInput = document.getElementById("emailInput");
    const countrySelect = document.getElementById("countrySelect");
    const messageInput = document.getElementById("messageInput");

    const nameError = document.getElementById("nameError");
    const emailError = document.getElementById("emailError");
    const messageError = document.getElementById("messageError");
    const successBanner = document.getElementById("successBanner");

    let isValid = true;

    // 1. Validate Name (minimum 3 characters)
    if (nameInput.value.trim().length < 3) {
      nameError.style.display = "block";
      nameError.textContent = "Please enter a valid name (at least 3 characters).";
      isValid = false;
    } else {
      nameError.style.display = "none";
    }

    // 2. Validate Email using regex pattern
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(emailInput.value.trim())) {
      emailError.style.display = "block";
      emailError.textContent = "Please enter a valid email address.";
      isValid = false;
    } else {
      emailError.style.display = "none";
    }

    // 3. Validate Message (minimum 10 characters)
    if (messageInput.value.trim().length < 10) {
      messageError.style.display = "block";
      messageError.textContent = "Message must be at least 10 characters long.";
      isValid = false;
    } else {
      messageError.style.display = "none";
    }

    // If all fields are valid, show success message
    if (isValid) {
      successBanner.style.display = "block";
      successBanner.textContent = "Thank you, " + nameInput.value.trim() + "! Your feedback has been successfully submitted.";

      // Reset the form
      feedbackForm.reset();

      // Automatically hide the message after 6 seconds
      setTimeout(function () {
        successBanner.style.display = "none";
      }, 6000);
    }
  });
}

/* ==========================================================
   Feature 5: XML Asynchronous Data Loader (DOMParser Demo)
   ========================================================== */
function initXmlLoader() {
  const loadXmlBtn = document.getElementById("loadXmlBtn");
  const xmlOutput = document.getElementById("xmlOutputContainer");
  const xmlStatus = document.getElementById("xmlStatusText");

  if (!loadXmlBtn || !xmlOutput) return;

  loadXmlBtn.addEventListener("click", function () {
    if (xmlStatus) {
      xmlStatus.textContent = "Fetching and reading heritage.xml...";
      xmlStatus.style.color = "var(--primary-blue)";
    }

    fetch("heritage.xml")
      .then(function (response) {
        if (!response.ok) {
          throw new Error("HTTP error: " + response.status);
        }
        return response.text();
      })
      .then(function (xmlString) {
        // Parse the XML string into an XML DOM Document
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(xmlString, "text/xml");

        const sites = xmlDoc.querySelectorAll("site");
        let htmlTable = `
          <table class="xml-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Site Name</th>
                <th>Country</th>
                <th>Category</th>
                <th>Year</th>
                <th>Historical Significance</th>
              </tr>
            </thead>
            <tbody>
        `;

        sites.forEach(function (site) {
          const id = site.querySelector("id") ? site.querySelector("id").textContent : "";
          const name = site.querySelector("name") ? site.querySelector("name").textContent : "";
          const country = site.querySelector("country") ? site.querySelector("country").textContent : "";
          const category = site.querySelector("category") ? site.querySelector("category").textContent : "";
          const year = site.querySelector("year") ? site.querySelector("year").textContent : "";
          const significance = site.querySelector("significance") ? site.querySelector("significance").textContent : "";

          htmlTable += `
            <tr>
              <td><strong>#${id}</strong></td>
              <td><strong>${name}</strong></td>
              <td>${country}</td>
              <td><span class="badge badge-${category.toLowerCase()}">${category}</span></td>
              <td>${year}</td>
              <td>${significance}</td>
            </tr>
          `;
        });

        htmlTable += `
            </tbody>
          </table>
        `;

        xmlOutput.innerHTML = htmlTable;
        xmlOutput.style.display = "block";

        if (xmlStatus) {
          xmlStatus.textContent = "Successfully loaded " + sites.length + " sites from heritage.xml!";
          xmlStatus.style.color = "#166534";
        }
      })
      .catch(function (error) {
        console.error("XML Load Error:", error);
        if (xmlStatus) {
          xmlStatus.textContent = "Notice: To fetch XML via JavaScript, run using VS Code Live Server.";
          xmlStatus.style.color = "#92400E";
        }
      });
  });
}
