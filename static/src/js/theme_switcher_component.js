/** @odoo-module **/

import { Component, useState, onMounted } from "@odoo/owl";

export class ThemeSwitcher extends Component {
    setup() {
        this.state = useState({
            primaryColor: "#3eb0ac",
            secondaryColor: "#ffffff",
        });
        onMounted(() => this.applyColors());
    }

    applyColors() {
        document.documentElement.style.setProperty('--primary-color', this.state.primaryColor);
        document.documentElement.style.setProperty('--secondary-color', this.state.secondaryColor);
    }

    saveColors() {
        this.applyColors();
    }

    get primaryColor() {
        return this.state.primaryColor;
    }

    set primaryColor(val) {
        this.state.primaryColor = val;
    }

    get secondaryColor() {
        return this.state.secondaryColor;
    }

    set secondaryColor(val) {
        this.state.secondaryColor = val;
    }
}
ThemeSwitcher.template = "artify_backend_theme.ThemeSwitcher";
