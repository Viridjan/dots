// Shortcut overlay: top-right, above every window, click-through (empty input
// mask, no keyboard focus). Shows the shortcuts of the focused app from
// `shortcuts --json` (docs/app-shortcuts.md), niri's own binds when the focused
// app has no section. Follows focus through niri's event stream.
import Quickshell
import Quickshell.Wayland
import Quickshell.Io
import QtQuick

ShellRoot {
    id: root
    property var data: ({ system: [], apps: [] })
    property string appId: ""
    property int offset: 0  // first row shown; ⌘⌥↓/↑ scroll a page (the panel takes no input)
    property int tab: 0     // ⌘⌥←/→ switch tabs: focused app (if listed), niri
    onAppIdChanged: { tab = 0; offset = 0 }
    onTabChanged: offset = 0
    readonly property var tabs: {
        const t = [{ title: "niri", rows: data.system }]
        const app = pick(appId)
        return app ? [app].concat(t) : t
    }
    readonly property var current: tabs[Math.min(tab, tabs.length - 1)]
    readonly property int maxRows: Math.floor(((Quickshell.screens.length ? Quickshell.screens[0].height : 1080) * 0.85 - 60) / 19)

    function norm(s) { return String(s || "").toLowerCase().replace(/[^a-z0-9.+]/g, "") }
    function pick(id) {
        const n = norm(id)
        if (n)
            for (const a of data.apps)
                for (const i of a.ids)
                    if (n === i || n.startsWith(i + ".") || n.endsWith("." + i))
                        return { title: a.title.replace(/ \(.*/, ""), rows: a.rows }
        return null
    }

    Process {
        running: true
        command: ["shortcuts", "--json"]
        stdout: StdioCollector { onStreamFinished: root.data = JSON.parse(text) }
    }
    Process {
        id: focused
        running: true
        command: ["niri", "msg", "--json", "focused-window"]
        stdout: StdioCollector {
            onStreamFinished: {
                const w = JSON.parse(text || "null")
                root.appId = w ? w.app_id : ""
            }
        }
    }
    Process {
        running: true
        command: ["niri", "msg", "--json", "event-stream"]
        stdout: SplitParser {
            onRead: line => {
                if (line.startsWith('{"WindowFocusChanged"') && !focused.running)
                    focused.running = true
            }
        }
    }

    PanelWindow {
        WlrLayershell.layer: WlrLayer.Overlay
        WlrLayershell.namespace: "shortcut-overlay"
        WlrLayershell.keyboardFocus: WlrKeyboardFocus.None
        exclusionMode: ExclusionMode.Ignore
        color: "transparent"
        anchors { top: true; right: true }
        margins { top: 16; right: 16 }
        implicitWidth: 560
        implicitHeight: box.height
        mask: Region {}

        Rectangle {
            id: box
            width: parent.width
            height: col.height + 24
            radius: 12
            color: "#d9101014"
            border.color: "#40ffffff"

            Column {
                id: col
                x: 14; y: 12
                width: parent.width - 28
                spacing: 2
                Row {
                    spacing: 6
                    bottomPadding: 6
                    Repeater {
                        model: root.tabs
                        Rectangle {
                            required property var modelData
                            required property int index
                            readonly property bool on: modelData === root.current
                            width: label.width + 16; height: label.height + 6; radius: 6
                            color: on ? "#d0bcff" : "#30ffffff"
                            Text {
                                id: label; anchors.centerIn: parent
                                text: modelData.title
                                color: parent.on ? "#1d1b20" : "#cccccc"; font.pixelSize: 12; font.bold: parent.on
                            }
                        }
                    }
                    Text {
                        text: "⌘⌥←/→"; color: "#777777"; font.pixelSize: 10
                        anchors.verticalCenter: parent.verticalCenter
                    }
                }
                Text {
                    text: root.current.title + "  ·  " + root.current.rows.length + " shortcuts"
                          + (root.current.rows.length > root.maxRows
                             ? "  ·  " + (root.offset + 1) + "–" + Math.min(root.offset + root.maxRows, root.current.rows.length) : "")
                    color: "#d0bcff"; font.pixelSize: 15; font.bold: true
                    bottomPadding: 6
                }
                Repeater {
                    model: root.current.rows.slice(root.offset, root.offset + root.maxRows)
                    Row {
                        required property var modelData
                        spacing: 10
                        Text {
                            width: 170; elide: Text.ElideRight
                            text: modelData[0]; color: "#ffffff"
                            font.family: "monospace"; font.pixelSize: 12
                        }
                        Text {
                            readonly property bool header: modelData[2] === "header"  // group title, e.g. Spotify
                            width: col.width - 170 - 40 - 20; elide: Text.ElideRight
                            text: modelData[1]; color: header ? "#d0bcff" : "#dddddd"
                            font.pixelSize: 12; font.bold: header
                        }
                        Text {
                            width: 40; horizontalAlignment: Text.AlignRight
                            text: modelData[2] === "Yes" ? "edit" : modelData[2] === "No" ? "fixed" : ""
                            color: modelData[2] === "Yes" ? "#8fd18f" : "#888888"; font.pixelSize: 10
                        }
                    }
                }
                Text {
                    visible: root.current.rows.length > root.maxRows
                    text: root.offset + root.maxRows < root.current.rows.length
                          ? "+" + (root.current.rows.length - root.offset - root.maxRows) + " more  ·  ⌘⌥↓ scroll"
                          : "end  ·  ⌘⌥↑ back"
                    color: "#999999"; font.pixelSize: 11; topPadding: 4
                }
            }
        }
    }

    IpcHandler {
        target: "shortcuts"
        function quit(): void { Qt.quit() }
        function down(): void {
            const last = Math.max(0, root.current.rows.length - root.maxRows)
            root.offset = Math.min(last, root.offset + root.maxRows - 2)
        }
        function right(): void { root.tab = (root.tabs.indexOf(root.current) + 1) % root.tabs.length }
        function left(): void { root.tab = (root.tabs.indexOf(root.current) + root.tabs.length - 1) % root.tabs.length }
        function up(): void { root.offset = Math.max(0, root.offset - root.maxRows + 2) }
    }
}
