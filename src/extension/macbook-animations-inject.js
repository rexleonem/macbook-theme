// MacBook dock magnification + window animations (injected via User Themes reload)
// SPDX-License-Identifier: MIT
import Clutter from 'gi://Clutter';
import GLib from 'gi://GLib';
import Meta from 'gi://Meta';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import * as WindowManager from 'resource:///org/gnome/shell/ui/windowManager.js';

const MAG_ANIM_TIME = 140;
const ORIG = Symbol('macbookAnimationsOriginals');
const PATCH_FLAG = '_macbookAnimationsPatched';

function findDashDash(actor) {
    if (!actor || !actor.get_children) return null;
    if (actor.name === 'dashtodockBox') {
        for (const c of actor.get_children()) {
            if (c && c._box && typeof c.iconSize === 'number')
                return c;
        }
    }
    for (const child of actor.get_children()) {
        const found = findDashDash(child);
        if (found) return found;
    }
    return null;
}

export class MacBookAnimations {
    constructor() {
        this._dash = null;
        this._magnified = new Set();
        this._lastMotion = 0;
        this._stageId = 0;
    }

    enable() {
        this._stageId = global.stage.connect('motion-event', (_, event) => {
            this._onMotion(event);
            return Clutter.EVENT_PROPAGATE;
        });
        this._patchWindowManager();
    }

    disable() {
        if (this._stageId) {
            global.stage.disconnect(this._stageId);
            this._stageId = 0;
        }
        this._resetMagnification(true);
        this._unpatchWindowManager();
        this._dash = null;
    }

    _getDash() {
        if (!this._dash || this._dash.is_finalized?.())
            this._dash = findDashDash(Main.layoutManager.uiGroup);
        return this._dash;
    }

    _onMotion(event) {
        if (Main.overview.visible || Main.overview.animationInProgress)
            return;
        const now = GLib.get_monotonic_time() / 1000;
        if (now - this._lastMotion < 16) return;
        this._lastMotion = now;

        const dash = this._getDash();
        if (!dash || !dash._box) return;

        const [px, py] = event.get_coords();
        const [bx, by] = dash._box.get_transformed_position();
        const [bw, bh] = dash._box.get_size();
        const horizontal = dash._isHorizontal !== false;
        const baseSize = dash.iconSize || 44;
        const peak = 1.35;
        const sigma = baseSize * 2.2;
        const boost = peak - 1;

        const padX = 160;
        const padY = 90;
        const near = horizontal
            ? py >= by - padY && py <= by + bh + padY && px >= bx - padX && px <= bx + bw + padX
            : px >= bx - padY && px <= bx + bw + padY && py >= by - padX && py <= by + bh + padX;
        if (!near) {
            this._resetMagnification();
            return;
        }

        for (const item of dash._box.get_children()) {
            if (!item.child) continue;
            const [ix, iy] = item.get_transformed_position();
            const iw = item.get_width();
            const ih = item.get_height();
            if (iw <= 0 || ih <= 0) continue;
            const cx = ix + iw / 2;
            const cy = iy + ih / 2;
            const dist = horizontal ? Math.abs(px - cx) : Math.abs(py - cy);
            const factor = Math.exp(-(dist * dist) / (2 * sigma * sigma));
            const scale = 1 + boost * factor;

            item.set_pivot_point(0.5, 1.0);
            item.remove_all_transitions();
            item.ease({
                scale_x: scale,
                scale_y: scale,
                translation_y: horizontal ? -10 * factor : 0,
                translation_x: horizontal ? 0 : -10 * factor,
                duration: MAG_ANIM_TIME,
                mode: Clutter.AnimationMode.EASE_OUT_QUAD,
            });
            this._magnified.add(item);
        }
    }

    _resetMagnification(immediate = false) {
        if (!this._magnified.size) return;
        for (const item of this._magnified) {
            if (!item || item.is_finalized?.()) continue;
            item.remove_all_transitions();
            if (immediate) {
                item.set_scale(1, 1);
                item.set_translation(0, 0, 0);
            } else {
                item.ease({
                    scale_x: 1,
                    scale_y: 1,
                    translation_x: 0,
                    translation_y: 0,
                    duration: MAG_ANIM_TIME,
                    mode: Clutter.AnimationMode.EASE_OUT_QUAD,
                });
            }
        }
        this._magnified.clear();
    }

    _patchWindowManager() {
        const proto = WindowManager.WindowManager.prototype;
        if (proto[PATCH_FLAG]) return;
        proto[PATCH_FLAG] = this;
        proto[ORIG] = {
            minimize: proto._minimizeWindow,
            map: proto._mapWindow,
            destroy: proto._destroyWindow,
        };
        proto._minimizeWindow = macbookMinimize;
        proto._mapWindow = macbookMap;
        proto._destroyWindow = macbookDestroy;
    }

    _unpatchWindowManager() {
        const proto = WindowManager.WindowManager.prototype;
        const orig = proto[ORIG];
        if (!orig) return;
        proto._minimizeWindow = orig.minimize;
        proto._mapWindow = orig.map;
        proto._destroyWindow = orig.destroy;
        delete proto[ORIG];
        delete proto[PATCH_FLAG];
    }
}

function macbookMinimize(shellwm, actor) {
    const types = [Meta.WindowType.NORMAL, Meta.WindowType.MODAL_DIALOG, Meta.WindowType.DIALOG];
    if (!this._shouldAnimateActor(actor, types)) {
        shellwm.completed_minimize(actor);
        return;
    }
    actor.set_scale(1, 1);
    this._minimizing.add(actor);
    let xDest, yDest, xScale, yScale;
    const [success, geom] = actor.meta_window.get_icon_geometry();
    const monitor = Main.layoutManager.monitors[actor.meta_window.get_monitor()];
    if (success) {
        xDest = geom.x; yDest = geom.y;
        xScale = geom.width / actor.width; yScale = geom.height / actor.height;
    } else if (monitor) {
        xDest = monitor.x; yDest = monitor.y; xScale = 0; yScale = 0;
    } else {
        WindowManager.WindowManager.prototype[ORIG].minimize.call(this, shellwm, actor);
        return;
    }
    actor.set_pivot_point(0.5, 0.0);
    actor.ease({
        x: xDest, y: yDest,
        scale_x: xScale * 0.65, scale_y: yScale,
        opacity: 0, duration: 420,
        mode: Clutter.AnimationMode.EASE_IN_OUT_EXPO,
        onStopped: () => this._minimizeWindowDone(shellwm, actor),
    });
}

async function macbookMap(shellwm, actor) {
    actor._windowType = actor.meta_window.get_window_type();
    actor.meta_window.connectObject('notify::window-type', () => {
        let type = actor.meta_window.get_window_type();
        if (type === actor._windowType) return;
        if (type === Meta.WindowType.MODAL_DIALOG || actor._windowType === Meta.WindowType.MODAL_DIALOG) {
            let parent = actor.get_meta_window().get_transient_for();
            if (parent) this._checkDimming(parent);
        }
        actor._windowType = type;
    }, actor);
    actor.meta_window.connect('unmanaged', window => {
        let parent = window.get_transient_for();
        if (parent) this._checkDimming(parent);
    });
    if (actor.meta_window.is_attached_dialog())
        this._checkDimming(actor.get_meta_window().get_transient_for());

    const types = [Meta.WindowType.NORMAL, Meta.WindowType.DIALOG, Meta.WindowType.MODAL_DIALOG];
    if (!this._shouldAnimateActor(actor, types)) {
        shellwm.completed_map(actor);
        return;
    }
    const isDialog = this._getAnimationWindowType(actor) !== Meta.WindowType.NORMAL;
    actor.set_pivot_point(0.5, 0.5);
    actor.scale_x = actor.scale_y = isDialog ? 0.96 : 0.92;
    actor.opacity = 0;
    actor.show();
    this._mapping.add(actor);
    await this._waitForOverviewToHide();
    actor.ease({
        opacity: 255, scale_x: 1, scale_y: 1,
        duration: isDialog ? 170 : 220,
        mode: isDialog ? Clutter.AnimationMode.EASE_OUT_CUBIC : Clutter.AnimationMode.EASE_OUT_BACK,
        onStopped: () => this._mapWindowDone(shellwm, actor),
    });
}

function macbookDestroy(shellwm, actor) {
    const window = actor.meta_window;
    window.disconnectObject(actor);
    if (window.is_attached_dialog())
        this._checkDimming(window.get_transient_for());
    const types = [Meta.WindowType.NORMAL, Meta.WindowType.DIALOG, Meta.WindowType.MODAL_DIALOG];
    if (!this._shouldAnimateActor(actor, types)) {
        shellwm.completed_destroy(actor);
        return;
    }
    if (this._getAnimationWindowType(actor) !== Meta.WindowType.NORMAL) {
        WindowManager.WindowManager.prototype[ORIG].destroy.call(this, shellwm, actor);
        return;
    }
    actor.set_pivot_point(0.5, 0.5);
    this._destroying.add(actor);
    actor.ease({
        opacity: 0, scale_x: 0.96, scale_y: 0.96,
        duration: 150, mode: Clutter.AnimationMode.EASE_IN_QUAD,
        onStopped: () => this._destroyWindowDone(shellwm, actor),
    });
}
