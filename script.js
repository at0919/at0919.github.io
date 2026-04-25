const text = "Hi, I'm Talha Ali.";
const element = document.getElementById("hero-heading");
const chars = "01";

let iterations = Array(text.length).fill(0);

function scramble() {
    const interval = setInterval(() => {
        let done = true;

        element.innerText = text.split("").map((letter, index) => {

            if(iterations[index] > 10) {
                return text[index];
            } 

            done = false;

            if(Math.random() < 0.3) {
                iterations[index] = 11;
                return text[index];
            }

            return chars[Math.floor(Math.random() * chars.length)];
        }).join("");

        if(done) {
            clearInterval(interval);
        }
    }, 150);
}

scramble();