# 🏛️ World Heritage Sites Explorer – Complete Source Code File

> **Project Name:** World Heritage Sites Explorer  
> **Course / Subject:** Web Technology Lab (Course Code: 30261107)  
> **Submitted By:** Keerti Sharma (Roll No: BTCB26O1033) & Krishna Rajpoot (Roll No: BTCB26O1036)  
> **Faculty Mentor:** Dr. Shradha Dubey, Assistant Professor  
> **Institution:** Madhav Institute of Technology & Science (MITS), Gwalior  
> **Academic Session:** January–June 2026 | Batch 2026–30  
> **Technologies Used:** HTML5 (Semantic), CSS3 (Flexbox/Grid/Variables), JavaScript (ES6+), XML  

---

## 📁 Project Directory Structure

```
World-Heritage-Website/
│
├── index.html        # Home Page (Hero banner, website intro, featured heritage sites)
├── sites.html        # Heritage Sites (11 heritage cards, live search bar, category filter)
├── categories.html   # Categories (Cultural, Natural, Mixed Heritage explanations & examples)
├── history.html      # Historical Significance (Chronological timeline table, key facts)
├── gallery.html      # Photo Gallery (CSS Flexbox layout, hover zoom, descriptive captions)
├── contact.html      # Contact & Feedback Form (JS client validation, XML DOM Parser demo)
│
├── style.css         # External stylesheet (Blue, gold, white modern responsive design)
├── script.js         # Interactive features (Search, filter, dark mode toggle, form validation, XML)
├── heritage.xml      # Structured XML database (6 UNESCO World Heritage Site records)
│
└── images/           # High-resolution heritage site photographs
    ├── hero-bg.jpg
    ├── tajmahal.jpg
    ├── greatwall.jpg
    ├── pyramids.jpg
    ├── machupicchu.jpg
    ├── colosseum.jpg
    ├── petra.jpg
    ├── stonehenge.jpg
    ├── angkorwat.jpg
    ├── galapagos.jpg
    ├── grandcanyon.jpg
    └── huangshan.jpg
```

---

## 📑 Table of Contents

1. [1. index.html (Home Page)](#index-html)
2. [2. sites.html (Heritage Sites Directory & Search/Filter)](#sites-html)
3. [3. categories.html (Cultural, Natural & Mixed Categories)](#categories-html)
4. [4. history.html (Historical Significance & Timeline)](#history-html)
5. [5. gallery.html (Photographic Gallery with Flexbox & Hover Effects)](#gallery-html)
6. [6. contact.html (Feedback Form & XML DOM Demonstration)](#contact-html)
7. [7. style.css (Complete Modern External CSS Stylesheet)](#style-css)
8. [8. script.js (Interactive JavaScript - Search, Filter, Theme, Validation, XML)](#script-js)
9. [9. heritage.xml (Structured UNESCO World Heritage XML Database)](#heritage-xml)

---

## <a id="index-html"></a>1. index.html (Home Page)
- **Filename:** `index.html`
- **Language:** `HTML`
- **Total Lines:** `120`

```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>World Heritage Sites Explorer - Home</title>
  <!-- Link to External Stylesheet -->
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- Website Header -->
  <header>
    <h1>World Heritage Sites Explorer</h1>
    <p>Discover and Protect the Wonders of Our Planet</p>
  </header>

  <!-- Navigation Menu Connecting All 6 Pages -->
  <nav>
    <a href="index.html" class="active">Home</a>
    <a href="sites.html">Heritage Sites</a>
    <a href="categories.html">Categories</a>
    <a href="history.html">Historical Significance</a>
    <a href="gallery.html">Gallery</a>
    <a href="contact.html">Contact / Feedback</a>
    <button type="button" class="theme-btn" id="themeToggleBtn">🌙 Dark Mode</button>
  </nav>

  <!-- Main Content Area -->
  <main>
    <!-- Welcome Hero Section -->
    <section class="hero-section">
      <h2>Welcome to World Heritage Sites Explorer</h2>
      <p>
        Explore the most precious cultural, natural, and mixed treasures recognized by UNESCO. From the ancient pyramids of Egypt to the mist-covered peaks of Machu Picchu, take a virtual journey through the monuments that define human history.
      </p>
      <a href="sites.html" class="btn-primary">Explore All Heritage Sites &rarr;</a>
    </section>

    <!-- About UNESCO World Heritage Section -->
    <section class="info-box">
      <h3>What is a UNESCO World Heritage Site?</h3>
      <p>
        A World Heritage Site is a landmark or area with legal protection by an international convention administered by the United Nations Educational, Scientific and Cultural Organization (UNESCO). World Heritage Sites are designated by UNESCO for having cultural, historical, scientific or other form of significance.
      </p>
      <p>
        The sites are judged to contain <strong>"cultural and natural heritage around the world considered to be of outstanding value to humanity."</strong>
      </p>
      <ul>
        <li><strong>Cultural Heritage:</strong> Historical monuments, architectural works, archaeological sites, and historic towns.</li>
        <li><strong>Natural Heritage:</strong> Outstanding physical, biological, and geological formations, and habitats of threatened animal species.</li>
        <li><strong>Mixed Heritage:</strong> Rare sites that fulfill both cultural and natural criteria simultaneously.</li>
      </ul>
    </section>

    <!-- Featured Heritage Sites Showcase -->
    <section>
      <h2 class="section-title">Featured World Heritage Sites</h2>
      <p class="section-desc">Get a glimpse of some of the most visited and iconic UNESCO sites across the globe.</p>

      <div class="cards-container">
        <!-- Site 1: Taj Mahal -->
        <article class="site-card">
          <img src="images/tajmahal.jpg" alt="Taj Mahal in Agra, India">
          <div class="site-card-body">
            <h3>Taj Mahal</h3>
            <span class="site-location">📍 Agra, India</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>
              An iconic white marble mausoleum built between 1631 and 1648 by Emperor Shah Jahan in memory of his favorite wife, Mumtaz Mahal.
            </p>
          </div>
        </article>

        <!-- Site 2: Great Wall of China -->
        <article class="site-card">
          <img src="images/greatwall.jpg" alt="Great Wall of China winding through mountains">
          <div class="site-card-body">
            <h3>Great Wall of China</h3>
            <span class="site-location">📍 Beijing, China</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>
              A colossal defensive fortification spanning over 21,000 kilometers, constructed across northern China to protect historical empires.
            </p>
          </div>
        </article>

        <!-- Site 3: Pyramids of Giza -->
        <article class="site-card">
          <img src="images/pyramids.jpg" alt="Great Pyramids of Giza in Egypt">
          <div class="site-card-body">
            <h3>Pyramids of Giza</h3>
            <span class="site-location">📍 Giza, Egypt</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>
              Standing for more than 4,500 years, the Great Pyramid of Khufu is the only surviving wonder of the Seven Wonders of the Ancient World.
            </p>
          </div>
        </article>
      </div>

      <div style="text-align: center; margin-top: 30px;">
        <a href="sites.html" class="btn-primary">View Full Directory of Sites &rarr;</a>
      </div>
    </section>
  </main>

  <!-- Website Footer -->
  <footer>
    <p>&copy; 2026 World Heritage Sites Explorer. An Educational Web Technology Project.</p>
    <p>Designed with Semantic HTML5, CSS Flexbox &amp; Vanilla JavaScript.</p>
  </footer>

  <!-- Floating Back to Top Button -->
  <button type="button" id="backToTopBtn" title="Back to Top">&uarr;</button>

  <!-- Link to External JavaScript -->
  <script src="script.js"></script>
</body>
</html>

```

---

## <a id="sites-html"></a>2. sites.html (Heritage Sites Directory & Search/Filter)
- **Filename:** `sites.html`
- **Language:** `HTML`
- **Total Lines:** `191`

```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>World Heritage Sites Explorer - Heritage Sites Directory</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- Header -->
  <header>
    <h1>World Heritage Sites Explorer</h1>
    <p>Discover and Protect the Wonders of Our Planet</p>
  </header>

  <!-- Navigation Bar -->
  <nav>
    <a href="index.html">Home</a>
    <a href="sites.html" class="active">Heritage Sites</a>
    <a href="categories.html">Categories</a>
    <a href="history.html">Historical Significance</a>
    <a href="gallery.html">Gallery</a>
    <a href="contact.html">Contact / Feedback</a>
    <button type="button" class="theme-btn" id="themeToggleBtn">🌙 Dark Mode</button>
  </nav>

  <!-- Main Content -->
  <main>
    <section>
      <h2 class="section-title">UNESCO World Heritage Sites Directory</h2>
      <p class="section-desc">Search by site name or filter by category to explore world famous cultural, natural, and mixed landmarks.</p>

      <!-- Live Search & Category Filter Bar -->
      <div class="filter-bar">
        <label for="siteSearchInput" class="sr-only" style="display:none;">Search Site:</label>
        <input type="text" id="siteSearchInput" placeholder="🔍 Search site by name (e.g. Taj, Colosseum)...">

        <label for="categoryFilterSelect" class="sr-only" style="display:none;">Category:</label>
        <select id="categoryFilterSelect">
          <option value="All">All Categories</option>
          <option value="Cultural">Cultural Heritage</option>
          <option value="Natural">Natural Heritage</option>
          <option value="Mixed">Mixed Heritage</option>
        </select>
      </div>

      <div style="text-align: center; margin-bottom: 20px;">
        <span id="resultCountText" style="font-weight: bold; color: var(--light-text);">Showing 11 Heritage Sites</span>
      </div>

      <!-- 11 UNESCO Heritage Site Cards -->
      <div class="cards-container" id="sitesCardsList">

        <!-- 1. Taj Mahal -->
        <article class="site-card" data-name="Taj Mahal" data-category="Cultural">
          <img src="images/tajmahal.jpg" alt="Taj Mahal in Agra, India">
          <div class="site-card-body">
            <h3>Taj Mahal</h3>
            <span class="site-location">📍 Agra, India</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>An immense mausoleum of white marble, built between 1631 and 1648 by the Mughal emperor Shah Jahan in memory of his favorite wife, Mumtaz Mahal.</p>
          </div>
        </article>

        <!-- 2. Great Wall of China -->
        <article class="site-card" data-name="Great Wall of China" data-category="Cultural">
          <img src="images/greatwall.jpg" alt="Great Wall of China">
          <div class="site-card-body">
            <h3>Great Wall of China</h3>
            <span class="site-location">📍 Beijing, China</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>Constructed over two millennia, this monumental fortification was built to protect agricultural regions from raids by nomadic pastoralists.</p>
          </div>
        </article>

        <!-- 3. Pyramids of Giza -->
        <article class="site-card" data-name="Pyramids of Giza" data-category="Cultural">
          <img src="images/pyramids.jpg" alt="Pyramids of Giza in Egypt">
          <div class="site-card-body">
            <h3>Pyramids of Giza</h3>
            <span class="site-location">📍 Giza, Egypt</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>Ancient royal tombs constructed during Egypt's Fourth Dynasty. Standing for over 4,500 years, they represent human engineering triumph.</p>
          </div>
        </article>

        <!-- 4. Machu Picchu -->
        <article class="site-card" data-name="Machu Picchu" data-category="Mixed">
          <img src="images/machupicchu.jpg" alt="Machu Picchu in Peru">
          <div class="site-card-body">
            <h3>Machu Picchu</h3>
            <span class="site-location">📍 Cusco Region, Peru</span>
            <span class="badge badge-mixed">Mixed Heritage</span>
            <p>A 15th-century Inca citadel situated on a mountain ridge 2,430 metres above sea level, seamlessly blending human architecture and Andean nature.</p>
          </div>
        </article>

        <!-- 5. Colosseum -->
        <article class="site-card" data-name="Colosseum" data-category="Cultural">
          <img src="images/colosseum.jpg" alt="Colosseum in Rome, Italy">
          <div class="site-card-body">
            <h3>Colosseum</h3>
            <span class="site-location">📍 Rome, Italy</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>The largest amphitheater built in the Roman Empire, completed in 80 AD, hosting gladiatorial contests and theatrical performances.</p>
          </div>
        </article>

        <!-- 6. Petra -->
        <article class="site-card" data-name="Petra" data-category="Cultural">
          <img src="images/petra.jpg" alt="The Treasury at Petra, Jordan">
          <div class="site-card-body">
            <h3>Petra</h3>
            <span class="site-location">📍 Ma'an Governorate, Jordan</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>Famous rock-cut architecture carved directly into vibrant pink sandstone cliffs, established around the 4th century BC by Nabataean Arabs.</p>
          </div>
        </article>

        <!-- 7. Stonehenge -->
        <article class="site-card" data-name="Stonehenge" data-category="Cultural">
          <img src="images/stonehenge.jpg" alt="Stonehenge megalithic circle in England">
          <div class="site-card-body">
            <h3>Stonehenge</h3>
            <span class="site-location">📍 Wiltshire, United Kingdom</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>A prehistoric megalithic stone circle monument erected around 2500 BC, aligned precisely with the sunrise of the summer solstice.</p>
          </div>
        </article>

        <!-- 8. Angkor Wat -->
        <article class="site-card" data-name="Angkor Wat" data-category="Cultural">
          <img src="images/angkorwat.jpg" alt="Angkor Wat temple in Cambodia">
          <div class="site-card-body">
            <h3>Angkor Wat</h3>
            <span class="site-location">📍 Siem Reap, Cambodia</span>
            <span class="badge badge-cultural">Cultural Heritage</span>
            <p>The largest religious monument in the world, built by King Suryavarman II in the 12th century as a temple dedicated to Vishnu.</p>
          </div>
        </article>

        <!-- 9. Galapagos Islands -->
        <article class="site-card" data-name="Galapagos Islands" data-category="Natural">
          <img src="images/galapagos.jpg" alt="Wildlife and scenery in Galapagos Islands">
          <div class="site-card-body">
            <h3>Galapagos Islands</h3>
            <span class="site-location">📍 Pacific Ocean, Ecuador</span>
            <span class="badge badge-natural">Natural Heritage</span>
            <p>A remote volcanic archipelago renowned for its distinct endemic wildlife that inspired Charles Darwin's groundbreaking theory of evolution.</p>
          </div>
        </article>

        <!-- 10. Grand Canyon -->
        <article class="site-card" data-name="Grand Canyon" data-category="Natural">
          <img src="images/grandcanyon.jpg" alt="Grand Canyon in Arizona, USA">
          <div class="site-card-body">
            <h3>Grand Canyon</h3>
            <span class="site-location">📍 Arizona, United States</span>
            <span class="badge badge-natural">Natural Heritage</span>
            <p>Carved by the Colorado River over millions of years, exposing nearly two billion years of Earth's geological history in layered rock walls.</p>
          </div>
        </article>

        <!-- 11. Mount Huangshan -->
        <article class="site-card" data-name="Mount Huangshan" data-category="Mixed">
          <img src="images/huangshan.jpg" alt="Mount Huangshan in China">
          <div class="site-card-body">
            <h3>Mount Huangshan</h3>
            <span class="site-location">📍 Anhui Province, China</span>
            <span class="badge badge-mixed">Mixed Heritage</span>
            <p>Celebrated for its scenery, twisted pine trees, and granite peaks, inspiring traditional Chinese landscape painting and classical poetry.</p>
          </div>
        </article>

      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer>
    <p>&copy; 2026 World Heritage Sites Explorer. An Educational Web Technology Project.</p>
    <p>Designed with Semantic HTML5, CSS Flexbox &amp; Vanilla JavaScript.</p>
  </footer>

  <!-- Back to Top Button -->
  <button type="button" id="backToTopBtn" title="Back to Top">&uarr;</button>

  <script src="script.js"></script>
</body>
</html>

```

---

## <a id="categories-html"></a>3. categories.html (Cultural, Natural & Mixed Categories)
- **Filename:** `categories.html`
- **Language:** `HTML`
- **Total Lines:** `105`

```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>World Heritage Sites Explorer - Categories</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- Header -->
  <header>
    <h1>World Heritage Sites Explorer</h1>
    <p>Discover and Protect the Wonders of Our Planet</p>
  </header>

  <!-- Navigation -->
  <nav>
    <a href="index.html">Home</a>
    <a href="sites.html">Heritage Sites</a>
    <a href="categories.html" class="active">Categories</a>
    <a href="history.html">Historical Significance</a>
    <a href="gallery.html">Gallery</a>
    <a href="contact.html">Contact / Feedback</a>
    <button type="button" class="theme-btn" id="themeToggleBtn">🌙 Dark Mode</button>
  </nav>

  <!-- Main Content -->
  <main>
    <section>
      <h2 class="section-title">UNESCO World Heritage Categories</h2>
      <p class="section-desc">UNESCO classifies World Heritage Sites into three distinct categories based on international criteria defined in the World Heritage Convention.</p>

      <!-- Category 1: Cultural Heritage -->
      <article class="category-block">
        <h3>1. Cultural Heritage Sites</h3>
        <p>
          Cultural heritage sites include historic buildings, ancient monuments, archaeological complexes, monumental sculptures, paintings, and cultural landscapes created through human ingenuity and historical events.
        </p>
        <p>
          To be inscribed as a Cultural site, the landmark must represent a masterpiece of human creative genius, exhibit an important interchange of human values, or bear exceptional testimony to a cultural tradition or civilization.
        </p>
        <h4>Famous Cultural Examples:</h4>
        <ul>
          <li><strong>Taj Mahal (India):</strong> Mughal white marble architecture symbolizing eternal love.</li>
          <li><strong>The Colosseum (Italy):</strong> The pinnacle of Roman imperial civil engineering.</li>
          <li><strong>Great Wall of China (China):</strong> Historic military defense structure stretching thousands of kilometers.</li>
          <li><strong>Pyramids of Giza (Egypt):</strong> Ancient stone pyramids constructed over four millennia ago.</li>
        </ul>
      </article>

      <!-- Category 2: Natural Heritage -->
      <article class="category-block">
        <h3>2. Natural Heritage Sites</h3>
        <p>
          Natural heritage sites consist of outstanding physical and biological formations, geological structures, and natural areas of exceptional beauty or scientific importance. They often serve as critical habitats for threatened plants and animals.
        </p>
        <p>
          These sites protect Earth's record of life, ongoing ecological and biological processes in evolution, and areas of exceptional natural beauty and aesthetic importance.
        </p>
        <h4>Famous Natural Examples:</h4>
        <ul>
          <li><strong>Galapagos Islands (Ecuador):</strong> Isolated Pacific islands home to rare species that inspired Charles Darwin.</li>
          <li><strong>Grand Canyon National Park (USA):</strong> Massive geological canyon carved by the Colorado River.</li>
          <li><strong>Great Barrier Reef (Australia):</strong> The world's largest coral reef ecosystem, visible from space.</li>
          <li><strong>Serengeti National Park (Tanzania):</strong> Famous for the annual circular migration of millions of wildebeest and zebras.</li>
        </ul>
      </article>

      <!-- Category 3: Mixed Heritage -->
      <article class="category-block">
        <h3>3. Mixed Cultural and Natural Heritage Sites</h3>
        <p>
          Mixed heritage sites satisfy both cultural and natural criteria simultaneously. They represent unique places where human culture, indigenous traditions, or ancient architecture coexist with exceptional natural landscapes and biodiversity.
        </p>
        <p>
          Because fulfilling both criteria is difficult, mixed sites are relatively rare among the worldwide list of heritage monuments.
        </p>
        <h4>Famous Mixed Examples:</h4>
        <ul>
          <li><strong>Machu Picchu (Peru):</strong> Inca royal estate integrating complex stone masonry into the Andean cloud forest ecosystem.</li>
          <li><strong>Mount Huangshan (China):</strong> Renowned granite peaks and pine trees that inspired classic Chinese art and literature.</li>
          <li><strong>Tikal National Park (Guatemala):</strong> Ancient Maya ceremonial pyramids surrounded by dense tropical rainforests.</li>
          <li><strong>Khangchendzonga National Park (India):</strong> Spectacular Himalayan peaks sacred to Tibetan Buddhist and Lepcha traditions.</li>
        </ul>
      </article>

      <div style="text-align: center; margin-top: 35px;">
        <a href="sites.html" class="btn-primary">Browse All Sites in Each Category &rarr;</a>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer>
    <p>&copy; 2026 World Heritage Sites Explorer. An Educational Web Technology Project.</p>
    <p>Designed with Semantic HTML5, CSS Flexbox &amp; Vanilla JavaScript.</p>
  </footer>

  <!-- Back to Top Button -->
  <button type="button" id="backToTopBtn" title="Back to Top">&uarr;</button>

  <script src="script.js"></script>
</body>
</html>

```

---

## <a id="history-html"></a>4. history.html (Historical Significance & Timeline)
- **Filename:** `history.html`
- **Language:** `HTML`
- **Total Lines:** `140`

```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>World Heritage Sites Explorer - Historical Significance</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- Header -->
  <header>
    <h1>World Heritage Sites Explorer</h1>
    <p>Discover and Protect the Wonders of Our Planet</p>
  </header>

  <!-- Navigation -->
  <nav>
    <a href="index.html">Home</a>
    <a href="sites.html">Heritage Sites</a>
    <a href="categories.html">Categories</a>
    <a href="history.html" class="active">Historical Significance</a>
    <a href="gallery.html">Gallery</a>
    <a href="contact.html">Contact / Feedback</a>
    <button type="button" class="theme-btn" id="themeToggleBtn">🌙 Dark Mode</button>
  </nav>

  <!-- Main Content Area -->
  <main>
    <section>
      <h2 class="section-title">The Value and Historical Significance</h2>
      <p class="section-desc">Understanding why conserving World Heritage Sites is vital for preserving human memory, cultural diversity, and ecological balance.</p>

      <!-- Importance Box with Ordered List -->
      <article class="info-box">
        <h3>Why are World Heritage Sites Important?</h3>
        <p>
          World Heritage Sites hold universal value that transcends national boundaries. Preserving these sites ensures that future generations can understand the origins of human civilisations, appreciate architectural marvels, and protect delicate ecosystems.
        </p>
        <h4>Key Global Objectives of Heritage Conservation:</h4>
        <ol>
          <li><strong>Preserving Human Identity:</strong> They serve as tangible links to our ancestors' philosophies, achievements, and cultures.</li>
          <li><strong>International Cooperation:</strong> Encourages treaty nations to collaborate during conflicts, natural disasters, and climate challenges.</li>
          <li><strong>Environmental Protection:</strong> Protects crucial biospheres, forests, and endangered wildlife habitats from industrial exploitation.</li>
          <li><strong>Sustainable Education &amp; Tourism:</strong> Generates cultural appreciation, educational opportunities, and sustainable livelihoods for local communities.</li>
        </ol>
      </article>

      <!-- Historical Facts Box with Unordered List -->
      <article class="info-box">
        <h3>Fascinating Historical Facts</h3>
        <ul>
          <li><strong>Ancient Longevity:</strong> The Great Pyramid of Giza was the tallest man-made structure in the world for more than 3,800 years until Lincoln Cathedral was built in 1311.</li>
          <li><strong>Acoustic Marvel:</strong> The Roman Colosseum had a massive retractable awning called the <em>velarium</em> operated by Roman sailors to shade spectators from rain and sun.</li>
          <li><strong>Astronomical Precision:</strong> Stonehenge was engineered with bluestones transported over 200 kilometers from Wales and aligned with solstices.</li>
          <li><strong>Earthquake Resistance:</strong> Inca builders at Machu Picchu used <em>ashlar</em> masonry where stones were shaped to fit without mortar, making walls shake during earthquakes and fall back into place.</li>
        </ul>
      </article>

      <!-- Chronological Historical Timeline Table -->
      <article class="info-box">
        <h3>Chronological Timeline of Famous Heritage Monuments</h3>
        <p>A historical overview of when these celebrated monuments and conventions came into existence:</p>

        <table class="timeline-table">
          <thead>
            <tr>
              <th>Approximate Era</th>
              <th>Monuments / Milestone Event</th>
              <th>Location</th>
              <th>Significance</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>c. 2560 BC</strong></td>
              <td>Construction of Great Pyramid of Giza</td>
              <td>Egypt</td>
              <td>Built as a pharaonic tomb; sole surviving Wonder of the Ancient World.</td>
            </tr>
            <tr>
              <td><strong>c. 2500 BC</strong></td>
              <td>Construction of Stonehenge</td>
              <td>England, UK</td>
              <td>Prehistoric ceremonial and astronomical megalithic circle.</td>
            </tr>
            <tr>
              <td><strong>c. 700 BC – 1644 AD</strong></td>
              <td>Construction of Great Wall of China</td>
              <td>China</td>
              <td>Massive defensive wall built across dynasties to guard imperial frontiers.</td>
            </tr>
            <tr>
              <td><strong>70 – 80 AD</strong></td>
              <td>Opening of the Roman Colosseum</td>
              <td>Rome, Italy</td>
              <td>Largest amphitheater of ancient classical civilization.</td>
            </tr>
            <tr>
              <td><strong>1113 – 1150 AD</strong></td>
              <td>Construction of Angkor Wat</td>
              <td>Cambodia</td>
              <td>Monumental Khmer temple dedicated to Hindu and later Buddhist devotion.</td>
            </tr>
            <tr>
              <td><strong>c. 1450 AD</strong></td>
              <td>Founding of Machu Picchu</td>
              <td>Peru</td>
              <td>Inca royal mountain estate surviving the Spanish conquest undisturbed.</td>
            </tr>
            <tr>
              <td><strong>1631 – 1648 AD</strong></td>
              <td>Construction of Taj Mahal</td>
              <td>Agra, India</td>
              <td>Masterpiece of Mughal symmetrical white marble architecture.</td>
            </tr>
            <tr>
              <td><strong>1972 AD</strong></td>
              <td>UNESCO World Heritage Convention</td>
              <td>Paris, France</td>
              <td>International treaty adopted to identify and protect humanity's heritage.</td>
            </tr>
          </tbody>
        </table>
      </article>
    </section>
  </main>

  <!-- Footer -->
  <footer>
    <p>&copy; 2026 World Heritage Sites Explorer. An Educational Web Technology Project.</p>
    <p>Designed with Semantic HTML5, CSS Flexbox &amp; Vanilla JavaScript.</p>
  </footer>

  <!-- Back to Top Button -->
  <button type="button" id="backToTopBtn" title="Back to Top">&uarr;</button>

  <script src="script.js"></script>
</body>
</html>

```

---

## <a id="gallery-html"></a>5. gallery.html (Photographic Gallery with Flexbox & Hover Effects)
- **Filename:** `gallery.html`
- **Language:** `HTML`
- **Total Lines:** `124`

```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>World Heritage Sites Explorer - Photo Gallery</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- Header -->
  <header>
    <h1>World Heritage Sites Explorer</h1>
    <p>Discover and Protect the Wonders of Our Planet</p>
  </header>

  <!-- Navigation Bar -->
  <nav>
    <a href="index.html">Home</a>
    <a href="sites.html">Heritage Sites</a>
    <a href="categories.html">Categories</a>
    <a href="history.html">Historical Significance</a>
    <a href="gallery.html" class="active">Gallery</a>
    <a href="contact.html">Contact / Feedback</a>
    <button type="button" class="theme-btn" id="themeToggleBtn">🌙 Dark Mode</button>
  </nav>

  <!-- Main Content Area -->
  <main>
    <section>
      <h2 class="section-title">World Heritage Sites Photo Gallery</h2>
      <p class="section-desc">A visual tour of breathtaking monuments, ancient cities, and natural wonders preserved for humanity.</p>

      <!-- Flexbox Image Gallery -->
      <div class="gallery-container">

        <!-- 1. Taj Mahal -->
        <figure class="gallery-item">
          <img src="images/tajmahal.jpg" alt="Taj Mahal in Agra, India">
          <figcaption class="gallery-caption">Taj Mahal (India)</figcaption>
        </figure>

        <!-- 2. Great Wall of China -->
        <figure class="gallery-item">
          <img src="images/greatwall.jpg" alt="Great Wall of China">
          <figcaption class="gallery-caption">Great Wall of China (China)</figcaption>
        </figure>

        <!-- 3. Pyramids of Giza -->
        <figure class="gallery-item">
          <img src="images/pyramids.jpg" alt="Pyramids of Giza in Egypt">
          <figcaption class="gallery-caption">Pyramids of Giza (Egypt)</figcaption>
        </figure>

        <!-- 4. Machu Picchu -->
        <figure class="gallery-item">
          <img src="images/machupicchu.jpg" alt="Machu Picchu in Peru">
          <figcaption class="gallery-caption">Machu Picchu (Peru)</figcaption>
        </figure>

        <!-- 5. Colosseum -->
        <figure class="gallery-item">
          <img src="images/colosseum.jpg" alt="Colosseum in Rome, Italy">
          <figcaption class="gallery-caption">The Roman Colosseum (Italy)</figcaption>
        </figure>

        <!-- 6. Petra -->
        <figure class="gallery-item">
          <img src="images/petra.jpg" alt="Treasury at Petra, Jordan">
          <figcaption class="gallery-caption">Ancient City of Petra (Jordan)</figcaption>
        </figure>

        <!-- 7. Stonehenge -->
        <figure class="gallery-item">
          <img src="images/stonehenge.jpg" alt="Stonehenge in England">
          <figcaption class="gallery-caption">Stonehenge (United Kingdom)</figcaption>
        </figure>

        <!-- 8. Angkor Wat -->
        <figure class="gallery-item">
          <img src="images/angkorwat.jpg" alt="Angkor Wat temple in Cambodia">
          <figcaption class="gallery-caption">Angkor Wat (Cambodia)</figcaption>
        </figure>

        <!-- 9. Galapagos Islands -->
        <figure class="gallery-item">
          <img src="images/galapagos.jpg" alt="Galapagos Islands in Ecuador">
          <figcaption class="gallery-caption">Galapagos Islands (Ecuador)</figcaption>
        </figure>

        <!-- 10. Grand Canyon -->
        <figure class="gallery-item">
          <img src="images/grandcanyon.jpg" alt="Grand Canyon in USA">
          <figcaption class="gallery-caption">Grand Canyon National Park (USA)</figcaption>
        </figure>

        <!-- 11. Mount Huangshan -->
        <figure class="gallery-item">
          <img src="images/huangshan.jpg" alt="Mount Huangshan in China">
          <figcaption class="gallery-caption">Mount Huangshan (China)</figcaption>
        </figure>

        <!-- 12. UNESCO Panoramic Banner -->
        <figure class="gallery-item">
          <img src="images/hero-bg.jpg" alt="UNESCO World Heritage Sites Overview">
          <figcaption class="gallery-caption">UNESCO Heritage Conservation</figcaption>
        </figure>

      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer>
    <p>&copy; 2026 World Heritage Sites Explorer. An Educational Web Technology Project.</p>
    <p>Designed with Semantic HTML5, CSS Flexbox &amp; Vanilla JavaScript.</p>
  </footer>

  <!-- Back to Top Button -->
  <button type="button" id="backToTopBtn" title="Back to Top">&uarr;</button>

  <script src="script.js"></script>
</body>
</html>

```

---

## <a id="contact-html"></a>6. contact.html (Feedback Form & XML DOM Demonstration)
- **Filename:** `contact.html`
- **Language:** `HTML`
- **Total Lines:** `114`

```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>World Heritage Sites Explorer - Contact &amp; Feedback</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- Header -->
  <header>
    <h1>World Heritage Sites Explorer</h1>
    <p>Discover and Protect the Wonders of Our Planet</p>
  </header>

  <!-- Navigation -->
  <nav>
    <a href="index.html">Home</a>
    <a href="sites.html">Heritage Sites</a>
    <a href="categories.html">Categories</a>
    <a href="history.html">Historical Significance</a>
    <a href="gallery.html">Gallery</a>
    <a href="contact.html" class="active">Contact / Feedback</a>
    <button type="button" class="theme-btn" id="themeToggleBtn">🌙 Dark Mode</button>
  </nav>

  <!-- Main Content Area -->
  <main>
    <section>
      <h2 class="section-title">Contact &amp; Feedback</h2>
      <p class="section-desc">Have a question or want to share feedback about a World Heritage Site? Send us a message using the form below.</p>

      <!-- Feedback Form Container -->
      <div class="form-container">
        <!-- Dynamic Success Banner -->
        <div id="successBanner" class="success-msg">
          Thank you! Your feedback has been successfully submitted.
        </div>

        <form id="feedbackForm" novalidate>
          <!-- Name Field -->
          <div class="form-group">
            <label for="nameInput">Your Full Name: *</label>
            <input type="text" id="nameInput" placeholder="Enter your full name (e.g. Rahul Sharma)">
            <p id="nameError" class="error-msg">Please enter your name (at least 3 characters).</p>
          </div>

          <!-- Email Field -->
          <div class="form-group">
            <label for="emailInput">Email Address: *</label>
            <input type="email" id="emailInput" placeholder="Enter your email (e.g. name@example.com)">
            <p id="emailError" class="error-msg">Please enter a valid email address.</p>
          </div>

          <!-- Country Field -->
          <div class="form-group">
            <label for="countrySelect">Select Your Country:</label>
            <select id="countrySelect">
              <option value="India">India</option>
              <option value="United States">United States</option>
              <option value="United Kingdom">United Kingdom</option>
              <option value="China">China</option>
              <option value="Egypt">Egypt</option>
              <option value="Italy">Italy</option>
              <option value="Peru">Peru</option>
              <option value="Australia">Australia</option>
              <option value="Other">Other</option>
            </select>
          </div>

          <!-- Message Field -->
          <div class="form-group">
            <label for="messageInput">Your Message / Feedback: *</label>
            <textarea id="messageInput" rows="5" placeholder="Write your thoughts or queries about World Heritage Sites..."></textarea>
            <p id="messageError" class="error-msg">Message must be at least 10 characters long.</p>
          </div>

          <!-- Submit Button -->
          <button type="submit" class="btn-submit">Submit Feedback &rarr;</button>
        </form>
      </div>
    </section>

    <!-- XML Demonstration Section -->
    <section class="xml-demo-box">
      <h3 style="color: var(--primary-blue); margin-bottom: 10px;">Interactive XML Data Demonstration</h3>
      <p style="color: var(--light-text); max-width: 700px; margin: 0 auto 15px auto;">
        This section demonstrates how structured data stored in <code>heritage.xml</code> can be loaded dynamically into the webpage using Vanilla JavaScript's <code>fetch()</code> API and <code>DOMParser</code>.
      </p>

      <button type="button" id="loadXmlBtn" class="btn-primary" style="margin-bottom: 12px;">
        Load Heritage Sites from XML 📜
      </button>

      <p id="xmlStatusText" style="font-weight: bold;"></p>

      <!-- Table placeholder populated by script.js -->
      <div id="xmlOutputContainer" style="display: none;"></div>
    </section>
  </main>

  <!-- Footer -->
  <footer>
    <p>&copy; 2026 World Heritage Sites Explorer. An Educational Web Technology Project.</p>
    <p>Designed with Semantic HTML5, CSS Flexbox &amp; Vanilla JavaScript.</p>
  </footer>

  <!-- Back to Top Button -->
  <button type="button" id="backToTopBtn" title="Back to Top">&uarr;</button>

  <script src="script.js"></script>
</body>
</html>

```

---

## <a id="style-css"></a>7. style.css (Complete Modern External CSS Stylesheet)
- **Filename:** `style.css`
- **Language:** `CSS`
- **Total Lines:** `620`

```css
/* ==========================================================
   Project: World Heritage Sites Explorer
   File: style.css
   Description: Simple, clean, beginner-friendly stylesheet
   Theme: Blue, White, and Golden Accent Colors
   ========================================================== */

/* 1. Global Reset & Variables */
:root {
  --primary-blue: #0F4C81;        /* Deep Classic UNESCO Blue */
  --light-blue: #E8F1F8;          /* Light Sky Blue for Backgrounds */
  --gold-accent: #D4AF37;         /* Elegant Golden Accent */
  --gold-hover: #B89628;          /* Darker Gold for Hovers */
  --dark-text: #222222;           /* Primary Body Text */
  --light-text: #555555;          /* Secondary Muted Text */
  --bg-color: #F8FAFC;            /* Clean Page Background */
  --card-bg: #FFFFFF;             /* Pure White Card Background */
  --border-color: #E2E8F0;        /* Subtle Border */
  --shadow: 0 4px 12px rgba(0, 0, 0, 0.08); /* Soft Shadow */
}

/* Dark Mode Theme Variables */
[data-theme="dark"] {
  --primary-blue: #1E3A8A;
  --light-blue: #1E293B;
  --dark-text: #F8FAFC;
  --light-text: #CBD5E1;
  --bg-color: #0F172A;
  --card-bg: #1E293B;
  --border-color: #334155;
  --shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Segoe UI', Arial, sans-serif;
  background-color: var(--bg-color);
  color: var(--dark-text);
  line-height: 1.6;
  transition: background-color 0.3s ease, color 0.3s ease;
}

/* 2. Header and Navigation */
header {
  background-color: var(--primary-blue);
  color: #FFFFFF;
  padding: 20px 10px;
  text-align: center;
  border-bottom: 4px solid var(--gold-accent);
}

header h1 {
  font-size: 28px;
  margin-bottom: 5px;
}

header p {
  font-size: 15px;
  color: #E0E7FF;
}

/* Sticky Navigation Bar */
nav {
  background-color: #0A2F54;
  display: flex;
  justify-content: center;
  align-items: center;
  flex-wrap: wrap;
  padding: 10px 15px;
  position: sticky;
  top: 0;
  z-index: 100;
  box-shadow: 0 2px 8px rgba(0,0,0,0.2);
}

nav a {
  color: #FFFFFF;
  text-decoration: none;
  padding: 8px 16px;
  margin: 4px 6px;
  font-weight: 600;
  font-size: 15px;
  border-radius: 4px;
  transition: background-color 0.2s, color 0.2s;
}

nav a:hover,
nav a.active {
  background-color: var(--gold-accent);
  color: #0A2F54;
}

/* Theme Toggle Button inside Navigation */
.theme-btn {
  background-color: transparent;
  color: var(--gold-accent);
  border: 1px solid var(--gold-accent);
  padding: 6px 14px;
  border-radius: 20px;
  cursor: pointer;
  font-weight: bold;
  font-size: 14px;
  margin-left: 15px;
  transition: all 0.2s;
}

.theme-btn:hover {
  background-color: var(--gold-accent);
  color: #0A2F54;
}

/* 3. Main Container */
main {
  max-width: 1100px;
  margin: 30px auto;
  padding: 0 20px;
}

/* Welcome Hero Section */
.hero-section {
  background: linear-gradient(rgba(15, 76, 129, 0.75), rgba(10, 47, 84, 0.85)), url('images/hero-bg.jpg');
  background-size: cover;
  background-position: center;
  color: #FFFFFF;
  padding: 60px 25px;
  text-align: center;
  border-radius: 8px;
  margin-bottom: 35px;
  box-shadow: var(--shadow);
}

.hero-section h2 {
  font-size: 32px;
  margin-bottom: 12px;
  color: #FFFFFF;
}

.hero-section p {
  font-size: 17px;
  max-width: 750px;
  margin: 0 auto 20px auto;
  line-height: 1.7;
  color: #F1F5F9;
}

.btn-primary {
  display: inline-block;
  background-color: var(--gold-accent);
  color: #0A2F54;
  padding: 10px 22px;
  font-size: 16px;
  font-weight: bold;
  text-decoration: none;
  border-radius: 4px;
  transition: background-color 0.2s;
  border: none;
  cursor: pointer;
}

.btn-primary:hover {
  background-color: var(--gold-hover);
}

/* Section Headings */
.section-title {
  text-align: center;
  color: var(--primary-blue);
  font-size: 26px;
  margin-bottom: 10px;
  position: relative;
}

[data-theme="dark"] .section-title {
  color: #93C5FD;
}

.section-desc {
  text-align: center;
  color: var(--light-text);
  max-width: 700px;
  margin: 0 auto 30px auto;
  font-size: 15px;
}

/* 4. Search and Filter Bar */
.filter-bar {
  display: flex;
  justify-content: center;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
  margin-bottom: 30px;
  background-color: var(--card-bg);
  padding: 15px;
  border-radius: 8px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border-color);
}

.filter-bar input[type="text"] {
  padding: 9px 14px;
  font-size: 15px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  width: 260px;
  background-color: var(--bg-color);
  color: var(--dark-text);
}

.filter-bar select {
  padding: 9px 14px;
  font-size: 15px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  background-color: var(--bg-color);
  color: var(--dark-text);
  cursor: pointer;
}

/* 5. Flexbox Cards (Heritage Sites) */
.cards-container {
  display: flex;
  flex-wrap: wrap;
  gap: 25px;
  justify-content: center;
}

.site-card {
  background-color: var(--card-bg);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: var(--shadow);
  border: 1px solid var(--border-color);
  width: 320px;
  display: flex;
  flex-direction: column;
  transition: transform 0.2s, box-shadow 0.2s;
}

.site-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

.site-card img {
  width: 100%;
  height: 200px;
  object-fit: cover;
  border-bottom: 3px solid var(--gold-accent);
}

.site-card-body {
  padding: 18px;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}

.site-card-body h3 {
  font-size: 20px;
  margin-bottom: 6px;
  color: var(--primary-blue);
}

[data-theme="dark"] .site-card-body h3 {
  color: #93C5FD;
}

.site-location {
  font-size: 14px;
  color: var(--light-text);
  margin-bottom: 8px;
  font-weight: 600;
}

.badge {
  display: inline-block;
  padding: 4px 10px;
  font-size: 12px;
  font-weight: bold;
  border-radius: 20px;
  margin-bottom: 12px;
  width: fit-content;
}

.badge-cultural {
  background-color: #FEF3C7;
  color: #92400E;
}

.badge-natural {
  background-color: #DCFCE7;
  color: #166534;
}

.badge-mixed {
  background-color: #E0E7FF;
  color: #3730A3;
}

.site-card-body p {
  font-size: 14px;
  color: var(--light-text);
  line-height: 1.5;
}

/* 6. Categories Page Styles */
.category-block {
  background-color: var(--card-bg);
  border-radius: 8px;
  padding: 25px;
  margin-bottom: 25px;
  box-shadow: var(--shadow);
  border-left: 6px solid var(--gold-accent);
}

.category-block h3 {
  color: var(--primary-blue);
  font-size: 22px;
  margin-bottom: 10px;
}

[data-theme="dark"] .category-block h3 {
  color: #93C5FD;
}

.category-block p {
  color: var(--light-text);
  margin-bottom: 12px;
}

.category-block ul {
  margin-left: 20px;
  color: var(--light-text);
}

.category-block li {
  margin-bottom: 6px;
}

/* 7. History & Timeline Styles */
.info-box {
  background-color: var(--card-bg);
  padding: 25px;
  border-radius: 8px;
  box-shadow: var(--shadow);
  margin-bottom: 25px;
}

.info-box h3 {
  color: var(--primary-blue);
  margin-bottom: 12px;
  font-size: 20px;
}

[data-theme="dark"] .info-box h3 {
  color: #93C5FD;
}

.info-box p {
  color: var(--light-text);
  margin-bottom: 12px;
}

.info-box ul, .info-box ol {
  margin-left: 22px;
  color: var(--light-text);
}

.info-box li {
  margin-bottom: 8px;
}

/* Historical Timeline Table */
.timeline-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 20px;
  font-size: 15px;
}

.timeline-table th, .timeline-table td {
  border: 1px solid var(--border-color);
  padding: 12px;
  text-align: left;
}

.timeline-table th {
  background-color: var(--primary-blue);
  color: #FFFFFF;
}

.timeline-table tr:nth-child(even) {
  background-color: var(--light-blue);
}

/* 8. Gallery Flexbox Layout */
.gallery-container {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  justify-content: center;
}

.gallery-item {
  width: 320px;
  background-color: var(--card-bg);
  border-radius: 8px;
  overflow: hidden;
  box-shadow: var(--shadow);
  border: 1px solid var(--border-color);
  text-align: center;
}

.gallery-item img {
  width: 100%;
  height: 220px;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.gallery-item:hover img {
  transform: scale(1.06);
}

.gallery-caption {
  padding: 12px;
  font-size: 15px;
  font-weight: 600;
  color: var(--dark-text);
}

/* 9. Contact / Feedback Form */
.form-container {
  max-width: 600px;
  margin: 0 auto;
  background-color: var(--card-bg);
  padding: 30px;
  border-radius: 8px;
  box-shadow: var(--shadow);
  border-top: 4px solid var(--gold-accent);
}

.form-group {
  margin-bottom: 18px;
}

.form-group label {
  display: block;
  font-weight: bold;
  margin-bottom: 6px;
  font-size: 14px;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid var(--border-color);
  border-radius: 4px;
  font-size: 14px;
  background-color: var(--bg-color);
  color: var(--dark-text);
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--primary-blue);
}

.btn-submit {
  width: 100%;
  background-color: var(--primary-blue);
  color: #FFFFFF;
  padding: 12px;
  font-size: 16px;
  font-weight: bold;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  transition: background-color 0.2s;
}

.btn-submit:hover {
  background-color: #0A2F54;
}

/* Success Message */
.success-msg {
  display: none;
  background-color: #DEF7EC;
  color: #03543F;
  border: 1px solid #31C48D;
  padding: 14px;
  border-radius: 6px;
  margin-bottom: 20px;
  text-align: center;
  font-weight: bold;
}

/* Error message */
.error-msg {
  color: #E02424;
  font-size: 13px;
  margin-top: 4px;
  display: none;
}

/* 10. XML Demonstration Section */
.xml-demo-box {
  background-color: var(--card-bg);
  border: 2px dashed var(--gold-accent);
  padding: 25px;
  border-radius: 8px;
  margin-top: 35px;
  text-align: center;
}

.xml-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 15px;
  text-align: left;
  font-size: 14px;
}

.xml-table th, .xml-table td {
  border: 1px solid var(--border-color);
  padding: 10px;
}

.xml-table th {
  background-color: var(--primary-blue);
  color: #FFFFFF;
}

/* 11. Footer & Back-to-Top Button */
footer {
  background-color: #0A2F54;
  color: #FFFFFF;
  text-align: center;
  padding: 25px 15px;
  margin-top: 50px;
  border-top: 3px solid var(--gold-accent);
}

footer p {
  margin-bottom: 6px;
  font-size: 14px;
}

/* Back to Top Floating Button */
#backToTopBtn {
  display: none;
  position: fixed;
  bottom: 25px;
  right: 25px;
  background-color: var(--gold-accent);
  color: #0A2F54;
  border: none;
  padding: 10px 15px;
  font-size: 18px;
  font-weight: bold;
  border-radius: 50px;
  cursor: pointer;
  box-shadow: 0 4px 10px rgba(0,0,0,0.3);
  z-index: 99;
  transition: transform 0.2s, background-color 0.2s;
}

#backToTopBtn:hover {
  background-color: var(--gold-hover);
  transform: translateY(-3px);
}

/* 12. Responsive Media Queries */
@media screen and (max-width: 768px) {
  header h1 {
    font-size: 24px;
  }
  nav {
    flex-direction: column;
    padding: 10px;
  }
  nav a {
    margin: 4px 0;
    width: 100%;
    text-align: center;
  }
  .theme-btn {
    margin: 8px 0 0 0;
    width: 100%;
  }
  .hero-section {
    padding: 40px 15px;
  }
  .hero-section h2 {
    font-size: 24px;
  }
  .filter-bar {
    flex-direction: column;
    width: 100%;
  }
  .filter-bar input[type="text"],
  .filter-bar select {
    width: 100%;
  }
  .site-card,
  .gallery-item {
    width: 100%;
  }
}

```

---

## <a id="script-js"></a>8. script.js (Interactive JavaScript - Search, Filter, Theme, Validation, XML)
- **Filename:** `script.js`
- **Language:** `JAVASCRIPT`
- **Total Lines:** `282`

```javascript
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

```

---

## <a id="heritage-xml"></a>9. heritage.xml (Structured UNESCO World Heritage XML Database)
- **Filename:** `heritage.xml`
- **Language:** `XML`
- **Total Lines:** `67`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!-- 
  Project: World Heritage Sites Explorer
  File: heritage.xml
  Description: Structured XML database of UNESCO World Heritage Sites
-->
<heritageSites>
    <site>
        <id>1</id>
        <name>Taj Mahal</name>
        <country>India</country>
        <category>Cultural</category>
        <year>1983</year>
        <significance>An immense mausoleum of white marble, built in Agra between 1631 and 1648 by the Mughal emperor Shah Jahan in memory of his favourite wife, Mumtaz Mahal. It is universally admired as a masterpiece of Muslim art in India.</significance>
        <image>images/tajmahal.jpg</image>
    </site>

    <site>
        <id>2</id>
        <name>Great Wall of China</name>
        <country>China</country>
        <category>Cultural</category>
        <year>1987</year>
        <significance>Continuously built from the 3rd century BC to the 17th century AD across northern China to defend imperial borders. Stretching thousands of kilometers, it is one of the greatest military architectural feats in human history.</significance>
        <image>images/greatwall.jpg</image>
    </site>

    <site>
        <id>3</id>
        <name>Pyramids of Giza</name>
        <country>Egypt</country>
        <category>Cultural</category>
        <year>1979</year>
        <significance>The ancient necropolis containing the Great Pyramid of Khufu, Khafre, Menkaure, and the Great Sphinx. Standing for over 4,500 years, the Great Pyramid is the sole surviving Wonder of the Ancient World.</significance>
        <image>images/pyramids.jpg</image>
    </site>

    <site>
        <id>4</id>
        <name>Machu Picchu</name>
        <country>Peru</country>
        <category>Mixed</category>
        <year>1983</year>
        <significance>Perched high in the Andes Mountains 2,430 meters above sea level, this 15th-century Inca sanctuary combines breathtaking monumental stone engineering with outstanding biological diversity in the cloud forests.</significance>
        <image>images/machupicchu.jpg</image>
    </site>

    <site>
        <id>5</id>
        <name>Colosseum</name>
        <country>Italy</country>
        <category>Cultural</category>
        <year>1980</year>
        <significance>Constructed of travertine limestone and concrete under the Flavian emperors in 70-80 AD, this monumental oval amphitheatre could hold over 50,000 spectators and symbolizes the architectural prowess of the Roman Empire.</significance>
        <image>images/colosseum.jpg</image>
    </site>

    <site>
        <id>6</id>
        <name>Galapagos Islands</name>
        <country>Ecuador</country>
        <category>Natural</category>
        <year>1978</year>
        <significance>A volcanic archipelago in the Pacific Ocean whose unusual animal life inspired Charles Darwin's theory of evolution by natural selection following his historic visit in 1835.</significance>
        <image>images/galapagos.jpg</image>
    </site>
</heritageSites>

```

---

## 🚀 How to Run the Website

### Method 1: Direct File Open
1. Navigate to the `World-Heritage-Website` folder.
2. Double-click `index.html` to open it in any modern browser (Google Chrome, Microsoft Edge, Mozilla Firefox, Safari).

### Method 2: VS Code Live Server
1. Open Visual Studio Code.
2. Open the `World-Heritage-Website` folder (`File` > `Open Folder...`).
3. Right-click on `index.html` and select **'Open with Live Server'**.

### Method 3: Python Built-in HTTP Server
Run the following command in terminal inside the directory:
```bash
python -m http.server 8000
```
Then visit `http://localhost:8000` in your web browser.

---
**End of Consolidated Source Code Archive**