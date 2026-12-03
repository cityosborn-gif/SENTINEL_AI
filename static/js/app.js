
document.addEventListener("DOMContentLoaded", () => {

    // ==================================
    // PASSWORD STRENGTH CHECKER
    // ==================================

    const passwordInput = document.getElementById("passwordInput");
    const togglePassword = document.getElementById("togglePassword");
    const passwordMeter = document.getElementById("passwordMeter");
    const passwordLevel = document.getElementById("passwordLevel");
    const passwordTips = document.getElementById("passwordTips");

    if (passwordInput) {
        passwordInput.addEventListener("input", () => {
            const password = passwordInput.value;
            const tips = [];
            let score = 0;

            if (!password) {
                passwordMeter.style.width = "0%";
                passwordLevel.textContent = "Waiting for input";
                passwordTips.innerHTML = "<li>Enter a made-up sample password.</li>";
                return;
            }

            if (password.length >= 12) score++;
            else tips.push("Use at least 12 characters.");

            if (password.length >= 16) score++;

            if (/[a-z]/.test(password) && /[A-Z]/.test(password)) score++;
            else tips.push("Mix uppercase and lowercase letters.");

            if (/[0-9]/.test(password)) score++;
            else tips.push("Consider including numbers.");

            if (/[^A-Za-z0-9]/.test(password)) score++;
            else tips.push("Consider including special characters.");

            const levels = [
                "Very weak",
                "Weak",
                "Fair",
                "Good",
                "Strong",
                "Very strong"
            ];

            passwordMeter.style.width = Math.round(score / 6 * 100) + "%";
            passwordLevel.textContent = levels[Math.min(score, 5)];

            if (tips.length === 0) {
                tips.push("Good character variety and length.");
                tips.push("Use a unique password for every account.");
            }

            passwordTips.innerHTML = "";

            tips.forEach(tip => {
                const item = document.createElement("li");
                item.textContent = tip;
                passwordTips.appendChild(item);
            });
        });
    }

    if (togglePassword && passwordInput) {
        togglePassword.addEventListener("click", () => {
            const hidden = passwordInput.type === "password";
            passwordInput.type = hidden ? "text" : "password";
            togglePassword.textContent = hidden ? "HIDE" : "SHOW";
        });
    }


    // ==================================
    // FILE HASH CALCULATOR
    // ==================================

    const fileInput = document.getElementById("fileInput");
    const hashResults = document.getElementById("hashResults");

    if (fileInput && hashResults) {

        fileInput.addEventListener("change", async () => {

            const file = fileInput.files[0];

            if (!file) return;

            hashResults.innerHTML = "<p class='muted'>Calculating file hashes...</p>";

            try {
                const fileData = await file.arrayBuffer();

                const sha256 = await crypto.subtle.digest("SHA-256", fileData);
                const sha512 = await crypto.subtle.digest("SHA-512", fileData);

                const toHex = buffer =>
                    Array.from(new Uint8Array(buffer))
                        .map(byte => byte.toString(16).padStart(2, "0"))
                        .join("");

                hashResults.innerHTML = `
                    <h3>File Information</h3>

                    <p class="muted">Name: ${escapeHTML(file.name)}</p>
                    <p class="muted">Size: ${file.size.toLocaleString()} bytes</p>

                    <h3>SHA-256</h3>
                    <code>${toHex(sha256)}</code>

                    <h3>SHA-512</h3>
                    <code>${toHex(sha512)}</code>
                `;

            } catch (error) {
                hashResults.textContent =
                    "Unable to calculate hashes. Try another file or browser.";
            }
        });
    }

    function escapeHTML(value) {
        return value.replace(/[&<>"']/g, character => ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        })[character]);
    }

});
