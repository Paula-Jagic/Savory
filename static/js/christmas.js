/* =========================================
   SAVORY CHRISTMAS EDITION
   ========================================= */

const lightsContainer =
    document.querySelector(".christmas-lights");

const snowContainer =
    document.querySelector(".snow-container");

const christmasToggle =
    document.getElementById("christmas-toggle");

const christmasTheme =
    document.getElementById("christmas-theme");

const heroImage = document.getElementById("hero-image");
const christmasColors = [
    "#e63946",  // Christmas red
    "#ffca3a",  // Warm yellow
    "#43aa64",  // Christmas green
    "#4895ef",  // Blue
    "#ff8c42",  // Orange
    "#e879a9"   // Pink
];

const heroTitle = document.getElementById("hero-title");

const heroDescription = document.getElementById("hero-description");


/* Random number generator */

function randomNumber(min, max) {
    return Math.random() * (max - min) + min;
}


/* Calculate the position of the wire */

function getWireHeight(x, width) {

    const numberOfCurves = Math.max(
        2,
        Math.round(width / 300)
    );

    const amplitude = width < 768 ? 12 : 20;

    return 7 + amplitude * (
        1 - Math.cos(
            (x / width) * Math.PI * 2 * numberOfCurves
        )
    ) / 2;
}


/* Create Christmas lights */

function createChristmasLights() {

    lightsContainer.replaceChildren();

    const width = lightsContainer.clientWidth;

    if (!width) {
        return;
    }

    const spacing = width < 768 ? 35 : 48;

    const numberOfLights = Math.floor(width / spacing);


    /* Create the wire */

    const svgNamespace = "http://www.w3.org/2000/svg";

    const svg = document.createElementNS(
        svgNamespace,
        "svg"
    );

    svg.setAttribute("class", "christmas-wire");

    svg.setAttribute(
        "viewBox",
        `0 0 ${width} 85`
    );

    svg.setAttribute(
        "preserveAspectRatio",
        "none"
    );


    const wire = document.createElementNS(
        svgNamespace,
        "path"
    );

    let path = "";


    for (let x = 0; x <= width; x += 2) {

        const y = getWireHeight(x, width);

        path += `${x === 0 ? "M" : "L"} ${x} ${y} `;
    }


    wire.setAttribute("d", path);
    wire.setAttribute("fill", "none");
    wire.setAttribute("stroke", "#354638");
    wire.setAttribute("stroke-width", "2.5");
    wire.setAttribute("stroke-linecap", "round");


    svg.appendChild(wire);
    lightsContainer.appendChild(svg);


    /* Create individual bulbs */

    for (let i = 0; i < numberOfLights; i++) {

        const light = document.createElement("div");

        light.classList.add("christmas-light");


        const x = (i + 0.5) * width / numberOfLights;

        const y = getWireHeight(x, width);


        const color =
            christmasColors[i % christmasColors.length];


        light.style.left = `${x}px`;
        light.style.top = `${y + 5}px`;


        light.style.setProperty(
            "--light-color",
            color
        );

        light.style.setProperty(
            "--rotation",
            `${randomNumber(-18, 18)}deg`
        );

        light.style.setProperty(
            "--duration",
            `${randomNumber(1.5, 3.5)}s`
        );

        light.style.setProperty(
            "--delay",
            `${randomNumber(-3, 0)}s`
        );


        lightsContainer.appendChild(light);
    }
}





/* =========================================
   SNOWFALL
   ========================================= */

function createSnowflakes() {

    snowContainer.replaceChildren();

    const numberOfSnowflakes =
        window.innerWidth < 768 ? 65 : 150;

    const snowflakeSymbols = ["❄", "❅", "❆"];


    for (let i = 0; i < numberOfSnowflakes; i++) {

        const snowflake = document.createElement("div");

        snowflake.classList.add("snowflake");


        const isCrystal = Math.random() < 0.2;


        if (isCrystal) {

            snowflake.classList.add("crystal");

            const randomIndex = Math.floor(
                Math.random() * snowflakeSymbols.length
            );

            snowflake.textContent =
                snowflakeSymbols[randomIndex];
        }


        const size = isCrystal
            ? randomNumber(10, 19)
            : randomNumber(2, 6);


        const duration = randomNumber(8, 22);


        snowflake.style.left =
            `${randomNumber(0, 100)}%`;


        snowflake.style.setProperty(
            "--size",
            `${size}px`
        );

        snowflake.style.setProperty(
            "--opacity",
            randomNumber(0.55, 1)
        );

        snowflake.style.setProperty(
            "--fall-duration",
            `${duration}s`
        );

        snowflake.style.setProperty(
            "--fall-delay",
            `${randomNumber(-duration, 0)}s`
        );

        snowflake.style.setProperty(
            "--drift",
            `${randomNumber(-80, 80)}px`
        );


        snowContainer.appendChild(snowflake);
    }
}





let resizeTimer;

window.addEventListener("resize", function () {

    clearTimeout(resizeTimer);

    resizeTimer = setTimeout(function () {

        if (christmasToggle.checked) {

            createChristmasLights();
            createSnowflakes();
        }

    }, 250);

});

/* =========================================
   CHRISTMAS THEME SWITCH
   ========================================= */

function setChristmasMode(enabled) {

    christmasTheme.disabled = !enabled;

    lightsContainer.hidden = !enabled;
    snowContainer.hidden = !enabled;

    christmasToggle.checked = enabled;


    // Change homepage image

    if (heroImage) {

        if (enabled) {

            heroImage.src = heroImage.dataset.christmas;
            heroImage.alt = "Christmas chocolate lava cake";

        } else {

            heroImage.src = heroImage.dataset.original;
            heroImage.alt = "Strawberry pancakes";

        }
    }


    // Change homepage title and description

    if (heroTitle && heroDescription) {

        if (enabled) {

            heroTitle.textContent =
                "Where Christmas tastes like home.";

            heroDescription.textContent =
                "Discover festive recipes, bake something special and fill your kitchen with the warmth of Christmas.";

        } else {

            heroTitle.textContent =
                "Good food. Good mood.";

            heroDescription.textContent =
                "Discover delicious recipes, plan your meals and create your personal cookbook.";

        }
    }


    // Manage Christmas decorations

    if (enabled) {

        createChristmasLights();
        createSnowflakes();

    } else {

        lightsContainer.replaceChildren();
        snowContainer.replaceChildren();

    }


    // Save user's preference

    localStorage.setItem("christmasMode", enabled);
}


/* Load saved preference */

const savedChristmasMode =
    localStorage.getItem("christmasMode");

setChristmasMode(savedChristmasMode !== "false");


/* Listen for switch changes */

christmasToggle.addEventListener("change", function () {

    setChristmasMode(christmasToggle.checked);

});