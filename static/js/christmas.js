/* =========================================
   SAVORY CHRISTMAS EDITION
   ========================================= */

const lightsContainer =
    document.querySelector(".christmas-lights");

const snowContainer =
    document.querySelector(".snow-container");


const christmasColors = [
    "#e63946",  // Christmas red
    "#ffca3a",  // Warm yellow
    "#43aa64",  // Christmas green
    "#4895ef",  // Blue
    "#ff8c42",  // Orange
    "#e879a9"   // Pink
];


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


createChristmasLights();


/* =========================================
   SNOWFALL
   ========================================= */

function createSnowflakes() {

    snowContainer.replaceChildren();

    const numberOfSnowflakes =
        window.innerWidth < 768 ? 45 : 110;


    for (let i = 0; i < numberOfSnowflakes; i++) {

        const snowflake = document.createElement("div");

        snowflake.classList.add("snowflake");


        const size = randomNumber(2, 6);

        const duration = randomNumber(7, 18);


        snowflake.style.left =
            `${randomNumber(0, 100)}%`;


        snowflake.style.setProperty(
            "--size",
            `${size}px`
        );

        snowflake.style.setProperty(
            "--opacity",
            randomNumber(0.35, 0.95)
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
            `${randomNumber(-60, 60)}px`
        );


        snowContainer.appendChild(snowflake);
    }
}


createSnowflakes();


/* Adjust decorations when resizing the window */

let resizeTimer;

window.addEventListener("resize", function () {

    clearTimeout(resizeTimer);

    resizeTimer = setTimeout(function () {

        createChristmasLights();
        createSnowflakes();

    }, 250);

});