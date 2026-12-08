// Click-through PDF overlay: a layer-shell surface above every window with an
// empty input mask, so clicks and keys go to whatever is underneath.
// Started by pdf-overlay (pages pre-rendered to PNG there); controlled via IPC.
import Quickshell
import Quickshell.Wayland
import Quickshell.Io
import QtQuick

ShellRoot {
    id: root
    property string dir: Quickshell.env("PDF_OVERLAY_DIR")
    property string corner: Quickshell.env("PDF_OVERLAY_CORNER") || "tr"
    property real alpha: parseFloat(Quickshell.env("PDF_OVERLAY_OPACITY") || "0.85")
    property int pages: parseInt(Quickshell.env("PDF_OVERLAY_PAGES") || "1")
    property int page: 1
    property bool shown: true

    PanelWindow {
        visible: root.shown
        WlrLayershell.layer: WlrLayer.Overlay
        WlrLayershell.namespace: "pdf-overlay"
        WlrLayershell.keyboardFocus: WlrKeyboardFocus.None
        exclusionMode: ExclusionMode.Ignore
        color: "transparent"
        anchors {
            top: root.corner[0] === "t"
            bottom: root.corner[0] === "b"
            left: root.corner[1] === "l"
            right: root.corner[1] === "r"
        }
        margins { top: 16; bottom: 16; left: 16; right: 16 }
        implicitWidth: Math.max(img.implicitWidth, 1)
        implicitHeight: Math.max(img.implicitHeight, 1)
        mask: Region {}

        Image {
            id: img
            // page 1 is rendered alone first; pdftoppm pads the rest to the page count's digits
            source: "file://" + root.dir + (root.page === 1 ? "/p-1.png"
                    : "/r-" + String(root.page).padStart(String(root.pages).length, "0") + ".png")
            opacity: root.alpha
            cache: false
        }
    }

    IpcHandler {
        target: "pdf"
        function next(): void { if (root.page < root.pages) root.page += 1 }
        function prev(): void { if (root.page > 1) root.page -= 1 }
        function goto(n: int): void { if (n >= 1 && n <= root.pages) root.page = n }
        function opacity(v: real): void { root.alpha = Math.max(0.05, Math.min(1, v)) }
        function toggle(): void { root.shown = !root.shown }
        function quit(): void { Qt.quit() }
    }
}
