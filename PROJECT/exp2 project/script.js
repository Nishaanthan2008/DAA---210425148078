function compareAlgorithms() {

    let text = document.getElementById("textInput").value;
    let pattern = document.getElementById("patternInput").value;

    if (text === "" || pattern === "") {
        alert("Please enter both Text and Pattern");
        return;
    }

    let results = [];

    // Naive
    let start = performance.now();
    let naive = naiveSearch(text, pattern);
    let end = performance.now();

    results.push({
        algorithm: "Naive",
        found: naive.positions.length > 0 ? "Yes" : "No",
        position: naive.positions.length ? naive.positions.join(", ") : "-",
        comparisons: naive.comparisons,
        time: (end - start).toFixed(4)
    });

    // Rabin-Karp
    start = performance.now();
    let rk = rabinKarp(text, pattern);
    end = performance.now();

    results.push({
        algorithm: "Rabin-Karp",
        found: rk.positions.length > 0 ? "Yes" : "No",
        position: rk.positions.length ? rk.positions.join(", ") : "-",
        comparisons: rk.comparisons,
        time: (end - start).toFixed(4)
    });

    // KMP
    start = performance.now();
    let kmp = kmpSearch(text, pattern);
    end = performance.now();

    results.push({
        algorithm: "KMP",
        found: kmp.positions.length > 0 ? "Yes" : "No",
        position: kmp.positions.length ? kmp.positions.join(", ") : "-",
        comparisons: kmp.comparisons,
        time: (end - start).toFixed(4)
    });

    showTable(results);
}


//---------------------- NAIVE ----------------------//

function naiveSearch(text, pattern) {

    let positions = [];
    let comparisons = 0;

    for (let i = 0; i <= text.length - pattern.length; i++) {

        let j = 0;

        while (j < pattern.length) {

            comparisons++;

            if (text[i + j] !== pattern[j])
                break;

            j++;
        }

        if (j === pattern.length)
            positions.push(i);
    }

    return { positions, comparisons };
}


//---------------------- HASH ----------------------//

function getHash(str) {

    let hash = 0;

    for (let i = 0; i < str.length; i++) {
        hash += str.charCodeAt(i);
    }

    return hash;
}


//---------------------- RABIN KARP ----------------------//

function rabinKarp(text, pattern) {

    let positions = [];
    let comparisons = 0;

    let patternHash = getHash(pattern);

    for (let i = 0; i <= text.length - pattern.length; i++) {

        let window = text.substring(i, i + pattern.length);

        comparisons++;

        if (getHash(window) === patternHash) {

            if (window === pattern)
                positions.push(i);

        }
    }

    return { positions, comparisons };
}


//---------------------- LPS ----------------------//

function buildLPS(pattern) {

    let lps = new Array(pattern.length).fill(0);

    let len = 0;
    let i = 1;

    while (i < pattern.length) {

        if (pattern[i] === pattern[len]) {

            len++;
            lps[i] = len;
            i++;

        }
        else {

            if (len !== 0) {
                len = lps[len - 1];
            }
            else {
                lps[i] = 0;
                i++;
            }

        }

    }

    return lps;
}


//---------------------- KMP ----------------------//

function kmpSearch(text, pattern) {

    let positions = [];
    let comparisons = 0;

    let lps = buildLPS(pattern);

    let i = 0;
    let j = 0;

    while (i < text.length) {

        comparisons++;

        if (text[i] === pattern[j]) {

            i++;
            j++;

            if (j === pattern.length) {

                positions.push(i - j);
                j = lps[j - 1];

            }

        }
        else {

            if (j !== 0)
                j = lps[j - 1];
            else
                i++;

        }

    }

    return { positions, comparisons };
}


//---------------------- DISPLAY ----------------------//

function showTable(results) {

    let html = `
    <table>
        <tr>
            <th>Algorithm</th>
            <th>Found</th>
            <th>Position</th>
            <th>Comparisons</th>
            <th>Time (ms)</th>
        </tr>
    `;

    let winner = results[0];

    results.forEach(r => {

        html += `
        <tr>
            <td>${r.algorithm}</td>
            <td>${r.found}</td>
            <td>${r.position}</td>
            <td>${r.comparisons}</td>
            <td>${r.time}</td>
        </tr>
        `;

        if (parseFloat(r.time) < parseFloat(winner.time))
            winner = r;

    });

    html += `
    </table>

    <br>

    <h3>🏆 Fastest Algorithm : ${winner.algorithm}</h3>
    `;

    document.getElementById("result").innerHTML = html;

}