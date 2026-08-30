document.addEventListener("DOMContentLoaded", () => {
    console.log("Cortex Studio Dashboard Initialized.");

    // Installer Trigger Buttons
    document.querySelectorAll(".btn-trigger-install").forEach(btn => {
        btn.addEventListener("click", async (e) => {
            const service = e.target.getAttribute("data-service");
            const originalText = e.target.textContent;
            e.target.textContent = "Launching...";
            e.target.disabled = true;

            try {
                const res = await fetch("/api/services/start", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ service: service, action: "start" })
                });
                const data = await res.json();
                alert(`[Cortex Studio]: ${data.message}`);
            } catch (err) {
                alert(`[Error]: ${err.message}`);
            } finally {
                e.target.textContent = originalText;
                e.target.disabled = false;
            }
        });
    });

    // Modal Control
    const modal = document.getElementById("modal-settings");
    const openBtn = document.getElementById("btn-open-settings");
    const closeBtns = document.querySelectorAll(".modal-close");

    if (openBtn && modal) {
        openBtn.addEventListener("click", () => {
            modal.classList.remove("hidden");
            loadEnvSettings();
        });

        closeBtns.forEach(btn => {
            btn.addEventListener("click", () => {
                modal.classList.add("hidden");
            });
        });
    }

    async function loadEnvSettings() {
        const fieldsContainer = document.getElementById("env-settings-fields");
        fieldsContainer.innerHTML = "<p>Loading configuration...</p>";

        try {
            const res = await fetch("/api/config/env");
            const data = await res.json();
            
            if (data.status === "ok") {
                let html = '<div style="display: flex; flex-direction: column; gap: 1rem;">';
                for (const [key, value] of Object.entries(data.env)) {
                    html += `
                        <div style="display: flex; flex-direction: column; gap: 0.25rem;">
                            <label style="font-size: 0.8rem; font-family: var(--font-mono); color: var(--color-ink-muted);">${key}</label>
                            <input type="text" name="${key}" value="${value || ''}" style="background: var(--color-surface-alt); border: 1px solid var(--color-hairline); color: var(--color-ink); padding: 0.6rem; border-radius: 6px; font-family: var(--font-mono); font-size: 0.85rem;">
                        </div>
                    `;
                }
                html += '</div>';
                fieldsContainer.innerHTML = html;
            }
        } catch (err) {
            fieldsContainer.innerHTML = `<p style="color: red;">Error loading settings: ${err.message}</p>`;
        }
    }

    // Save Settings
    const form = document.getElementById("settings-form");
    if (form) {
        form.addEventListener("submit", async (e) => {
            e.preventDefault();
            const inputs = form.querySelectorAll("input");
            const envVars = {};
            inputs.forEach(input => {
                envVars[input.name] = input.value;
            });

            try {
                const res = await fetch("/api/config/env", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ env_vars: envVars })
                });
                const data = await res.json();
                alert(`[Cortex Studio]: ${data.message}`);
                modal.classList.add("hidden");
            } catch (err) {
                alert(`[Error saving settings]: ${err.message}`);
            }
        });
    }
});
