// Menüleiste unten

// Menüleiste am unteren Rand
class AmpereNavCard extends HTMLElement {
  setConfig(config) {
    if (!this.shadowRoot) this.attachShadow({ mode: "open" });
    this.shadowRoot.innerHTML = `
      <style>
        nav { display: flex; justify-content: space-around; padding: 6px;
              border-radius: 28px; background: var(--card-background-color, #fff);
              box-shadow: 0 2px 10px rgba(0, 0, 0, .3); }
        button { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 2px;
                 border: 0; background: none; padding: 6px; cursor: pointer; font: inherit;
                 font-size: 12px; color: var(--secondary-text-color); }
        button.active { color: var(--warning-color, #f4900c); }
      </style>
      <nav>${config.items.map((item) => `
        <button data-path="${item.path}" class="${item.path === config.active ? "active" : ""}">
          <ha-icon icon="${item.icon}"></ha-icon>${item.label}
        </button>`).join("")}
      </nav>`;
    for (const button of this.shadowRoot.querySelectorAll("button")) {
      button.addEventListener("click", () => this._open(button.dataset.path));
    }
  }

  getCardSize() {
    return 1;
  }

  _open(path) {
    const dashboard = window.location.pathname.split("/")[1];
    window.history.pushState(null, "", `/${dashboard}/${path}`);
    window.dispatchEvent(new CustomEvent("location-changed", { detail: { replace: false } }));
  }
}

customElements.define("ampere-nav-card", AmpereNavCard);
