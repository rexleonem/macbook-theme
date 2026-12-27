// MacBook Animations — preferences
// SPDX-License-Identifier: MIT

import Adw from 'gi://Adw';
import Gio from 'gi://Gio';
import Gtk from 'gi://Gtk';

import {ExtensionPreferences} from 'resource:///org/gnome/Shell/Extensions/js/extensions/prefs.js';

export default class MacBookAnimationsPrefs extends ExtensionPreferences {
    fillPreferencesWindow(window) {
        const settings = this.getSettings();
        const page = new Adw.PreferencesPage({title: 'MacBook Animations'});
        const group = new Adw.PreferencesGroup({
            title: 'Motion',
            description: 'macOS-inspired animations for your Ubuntu desktop',
        });

        const rows = [
            ['dock-magnification', 'Dock magnification', 'Enlarge icons as the pointer approaches the Dock'],
            ['genie-minimize', 'Genie-style minimize', 'Pull minimized windows down into their Dock icon'],
            ['spring-windows', 'Spring window animations', 'Subtle scale-and-fade when opening or closing windows'],
        ];
        for (const [key, title, subtitle] of rows) {
            const row = new Adw.SwitchRow({title, subtitle});
            settings.bind(key, row, 'active', Gio.SettingsBindFlags.DEFAULT);
            group.add(row);
        }

        const peak = new Adw.SpinRow({
            title: 'Peak magnification',
            subtitle: 'Maximum icon scale near the pointer',
            min: 1.0,
            max: 1.7,
            step: 0.02,
            digits: 2,
        });
        settings.bind('magnification-peak', peak, 'value', Gio.SettingsBindFlags.DEFAULT);
        group.add(peak);

        page.add(group);
        window.add(page);
    }
}
